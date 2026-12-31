#!/usr/bin/env python3
"""Build a validated immutable injury handoff from public report inputs; never publishes."""
import argparse,csv,datetime,hashlib,json,re,shutil,unicodedata
from pathlib import Path
HEAD=['season','week','game_id','team','opponent','player_name','gsis_id','position','record_type','status','injury','practice','observed_at_utc','certainty','source_url','notes']
GAME=['season','week','game_id','away_team','home_team','kickoff_at_utc','gameday_inactives_status','source_url']
VOCAB={'game_status':{'OUT','DOUBTFUL','QUESTIONABLE','NO_DESIGNATION'},'gameday_status':{'INACTIVE','ACTIVE'},'practice':{'DNP','LP','FP'},'transaction':{'IR','PUP','NFI','ACTIVATED','SUSPENDED','OTHER'},'reported_status':{'REPORTED_OUT','REPORTED_DOUBTFUL','REPORTED_QUESTIONABLE','REPORTED_ACTIVE','OTHER'},'role_note':{'PROJECTED_REPLACEMENT','CONFIRMED_STARTER','CONDITIONAL','OTHER'}}
TEAM={'LAR':'LA','JAC':'JAX','WSH':'WAS'}
def team(t):return TEAM.get(t,t)
def norm(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
def ts(s):
    x=datetime.datetime.fromisoformat(s.replace('Z','+00:00'));assert x.utcoffset()==datetime.timedelta(0),s;return x
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def url(s):return s.startswith('https://') and len(s)>10
def readcsv(p,head=None):
    with p.open(newline='',encoding='utf-8-sig') as f:
        r=csv.DictReader(f)
        if head: assert set(r.fieldnames)==set(head),(p,r.fieldnames)
        return list(r)
def writecsv(p,head,rows):
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=head,lineterminator='\n');w.writeheader();w.writerows(rows)
def prepare(inp,out,ids_path,meta,previous):
    y,w=int(meta['season']),int(meta['week']);assert 1<=w<=18
    cut=ts(meta['captured_at_utc']);phase=meta['phase'];assert phase
    assert cut<=datetime.datetime.now(datetime.timezone.utc)
    prior=None
    if previous:
        assert previous['schema_version']==1 and re.fullmatch('[a-f0-9]{64}',previous['packet_id'])
        if (int(previous['season']),int(previous['week']))==(y,w):
            assert cut>ts(previous['captured_at_utc']),'stale or duplicate capture; latest must not regress'
            prior=previous['packet_id']
        else: assert (int(previous['season']),int(previous['week']))<(y,w),'stale season/week'
    games=readcsv(inp/'games.csv',GAME);assert games and len({g['game_id'] for g in games})==len(games)
    gameby={g['game_id']:g for g in games};assert len(set([team(g[t]) for g in games for t in ('away_team','home_team')]))==len(games)*2
    evidence=meta.get('game_designation_evidence',{})
    for g in games:
        assert (int(g['season']),int(g['week']))==(y,w);assert ts(g['kickoff_at_utc']);assert url(g['source_url'])
        assert g['gameday_inactives_status'] in ('official_complete','partial','pending','played')
        for t in ('away_team','home_team'):g[t]=team(g[t])
        flags=[]
        for t in ('away_team','home_team'):
            e=evidence.get(g['game_id'],{}).get(g[t],{})
            v=e.get('status','pending');assert v in ('final','partial','pending')
            if v!='pending':assert url(e.get('source_url','')),'designation verification needs an actual source'
            flags.append(v)
        g['designations_status']='final' if flags==['final','final'] else 'pending' if flags==['pending','pending'] else 'partial'
    # Current season public NGS/nflverse player file, exact normalized name and team only.
    index={};byid={}
    for x in readcsv(ids_path):
        if x.get('last_season')!=str(y) or not x.get('gsis_id') or not x.get('latest_team'):continue
        gid=x['gsis_id'];t=team(x['latest_team'])
        if not re.fullmatch(r'\d{2}-\d{7}',gid):continue
        # Only public same-source name aliases, never fuzzy matching.
        aliases={norm(x.get('display_name','')),norm(x.get('football_name','')),norm(x.get('first_name','')+' '+x.get('last_name','')+' '+x.get('suffix','')),norm(x.get('common_first_name','')+' '+x.get('last_name','')+' '+x.get('suffix',''))}
        for a in aliases- {''}:index.setdefault((a,t),set()).add(gid)
        byid.setdefault(gid,set()).add(t)
    rows=readcsv(inp/'injuries.csv',HEAD);seen=set();sources=set();matches=0;conflicts=0
    for r in rows:
        assert (int(r['season']),int(r['week']))==(y,w)
        assert r['record_type'] in VOCAB and r['status'] in VOCAB[r['record_type']],r
        assert r['certainty'] in ('official','reported','unresolved')
        if r['record_type'] in ('gameday_status','game_status','transaction'):assert r['certainty']=='official'
        assert url(r['source_url']) and r['player_name'].strip() and ts(r['observed_at_utc'])<=cut
        sources.add(r['source_url']);g=gameby[r['game_id']];r['team']=team(r['team']);r['opponent']=team(r['opponent'])
        assert {r['team'],r['opponent']}=={g['away_team'],g['home_team']} and r['team']!=r['opponent']
        key=(r['game_id'],r['team'],norm(r['player_name']),r['record_type'],r['status'],r['observed_at_utc'],r['source_url']);assert key not in seen,('duplicate observation',key);seen.add(key)
        candidates=index.get((norm(r['player_name']),r['team']),set());supplied=r['gsis_id']
        if len(candidates)==1 and (not supplied or supplied in candidates):
            r['gsis_id']=next(iter(candidates));matches+=1
        else:
            if supplied or len(candidates)>1:
                conflicts+=1;r['notes']=(r['notes']+'; ' if r['notes'] else '')+'GSIS conflict/unverified, left blank'
            r['gsis_id']=''
    assert (inp/'report.pdf').read_bytes()[:5]==b'%PDF-'
    out.mkdir(parents=True,exist_ok=True);shutil.copyfile(inp/'report.pdf',out/'report.pdf')
    writecsv(out/'injuries.csv',HEAD,rows);writecsv(out/'games.csv',GAME+['designations_status'],games)
    from collections import Counter
    files={f:{'bytes':(out/f).stat().st_size,'sha256':hashfile(out/f),**({'rows':len(rows) if f=='injuries.csv' else len(games)} if f.endswith('.csv') else {})} for f in ('report.pdf','injuries.csv','games.csv')}
    idsource={'url':meta.get('gsis_source_url','https://github.com/nflverse/nflverse-data/releases/download/players/players.csv'),'sha256':hashfile(ids_path),'file_observed_at_utc':datetime.datetime.fromtimestamp(ids_path.stat().st_mtime,datetime.timezone.utc).isoformat(),'matching_rule':'unique exact normalized source name + latest_team; unresolved or conflicting IDs blank'}
    for g in games:sources.add(g['source_url'])
    for es in evidence.values():
        for e in es.values():
            if url(e.get('source_url','')):sources.add(e['source_url'])
    pid=hashlib.sha256(json.dumps([y,w,phase,meta['captured_at_utc'],prior,files,idsource['sha256'],evidence],sort_keys=True).encode()).hexdigest();prefix=f'injury-data/snapshots/{y}/week-{w}/{pid}'
    manifest=dict(schema_version=1,injury_schema_revision=2,packet_id=pid,previous_packet_id=prior,season=y,week=w,phase=phase,captured_at_utc=meta['captured_at_utc'],published_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),observation_scope=meta['observation_scope'],files={f:dict(v,path=prefix+'/'+f) for f,v in files.items()},status_counts=dict(Counter(r['status'] for r in rows)),gsis_coverage={'matched_rows':matches,'total_rows':len(rows),'unmatched_rows':len(rows)-matches,'conflict_rows':conflicts,'percent':round(matches/len(rows)*100,2) if rows else None},gsis_source=idsource,designations_status_counts=dict(Counter(g['designations_status'] for g in games)),game_designation_evidence=evidence,limitations=meta.get('limitations',[]),source_urls=sorted(sources))
    (out/'latest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    assert all(hashfile(out/f)==v['sha256'] for f,v in manifest['files'].items())
    return manifest
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--ids',required=True,type=Path);ap.add_argument('--metadata',required=True,type=Path);ap.add_argument('--previous',required=True,type=Path);a=ap.parse_args()
    m=prepare(a.input,a.out,a.ids,json.loads(a.metadata.read_text()),json.loads(a.previous.read_text()))
    print(json.dumps({k:m[k] for k in ('packet_id','previous_packet_id','gsis_coverage','designations_status_counts','files')},indent=2))
