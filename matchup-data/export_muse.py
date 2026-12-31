#!/usr/bin/env python3
"""Produce licensed public-source derived handoff, never raw PFR/paid data."""
import argparse,collections,csv,datetime,hashlib,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def avg(vals): return round(sum(vals)/len(vals),4) if vals else None
def div(a,b): return round(a/b,4) if b else None
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvwrite(p,rows):
    assert rows
    with p.open('w',encoding='utf-8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');wr.writeheader();wr.writerows(rows)
def export(src,out):
    d=json.loads(src.read_text());out.mkdir(parents=True,exist_ok=True)
    assert d['schema']==1 and len(set(g['offense'] for g in d['games']))==32
    # Only completed prior-week observations go into a target week's packet.
    incomplete=sorted([g for g in d['schedule'] if not g['completed']],key=lambda g:g['week'])
    target=incomplete[0]['week'] if incomplete else None
    cutoff=target-1 if target else d['through']
    if cutoff<1:raise ValueError('No completed prior week available')
    cutoff=min(cutoff,d['through'])
    groups=['LB','DL','DB','DE','DT','CB','S']
    games=collections.defaultdict(list)
    for g in d['games']:
        if g['week']<=cutoff:games[g['offense']].append(g)
    assert len(games)==32 and all(games[t] for t in games)
    sched=[g for g in d['schedule'] if g['week']==target] if target else []
    opp={t:g['home'] if t==g['away'] else g['away'] for g in sched for t in [g['home'],g['away']]}
    if target: assert len(opp)==32 or 1<=target<=14 # bye weeks may have fewer
    first=min([g['date']+'T'+g['time']+':00' for g in sched],default=None)
    # ET schedule timestamps, no imputed exact kickoff timestamp on malformed records.
    from zoneinfo import ZoneInfo
    first_iso=datetime.datetime.fromisoformat(first).replace(tzinfo=ZoneInfo('America/New_York')).isoformat() if first else None
    generated=datetime.datetime.fromisoformat(d['generated'])
    first_at=datetime.datetime.fromisoformat(first_iso) if first_iso else None
    is_prekickoff=bool(first_at and generated<first_at)
    assert d.get('coverage_schema')==1, 'Coverage metadata required; refresh database first'
    assert d.get('pass_rush_context_schema')==1, 'Pass-rush context metadata required; refresh database first'
    ds=d['designation_source']
    metrics=[]
    for offense in sorted(games):
        gl=sorted(games[offense],key=lambda x:x['week'])
        for window,size in [('season',99),('last3',3),('last5',5)]:
            gg=gl[-size:];n=len(gg);plays=sum(g['plays'] for g in gg)
            pres=[g for g in gg if g.get('pressure') is not None];passplays=sum(g['pass_attempts']+g['sacks'] for g in pres)
            for group in groups:
                def pg(k):return avg([g['pos'][group][k] for g in gg])
                # Average by game; per-100 divides total credits by total offensive plays.
                t=pg('tackles')
                # Schedule adjustment: compare this offense to other games of opponent defenses through cutoff.
                other_obs=0; other_expected=0
                for g in gg:
                    others=[x for a in games.values() for x in a if x['defense']==g['defense'] and x['game']!=g['game']]
                    denom=sum(x['plays'] for x in others)
                    if denom:
                        other_obs+=g['pos'][group]['tackles'];other_expected+=g['plays']*sum(x['pos'][group]['tackles'] for x in others)/denom
                metrics.append(dict(season=d['season'],target_week=target,through_week=cutoff,offense_team=offense,defense_week_opponent=opp.get(offense),position_group=group,window=window,games=n,offensive_plays=plays,offensive_plays_per_game=avg([g['plays'] for g in gg]),rush_attempts_per_game=avg([g['rush'] for g in gg]),pass_attempts_per_game=avg([g['pass_attempts'] for g in gg]),combined_tackles_per_game=t,tackles_per_100_plays=div(100*sum(g['pos'][group]['tackles'] for g in gg),plays),primary_solo_per_game=avg([g['pos'][group]['solo']+g['pos'][group]['primary_assisted'] for g in gg]),assists_per_game=pg('assists'),sacks_per_game=pg('sacks'),qb_hits_per_game=pg('hits'),tfl_per_game=pg('tfl'),interceptions_per_game=pg('interceptions'),passes_defended_per_game=pg('pd'),forced_fumbles_per_game=pg('ff'),run_play_tackle_credits_per_game=pg('run_tackles'),pass_play_tackle_credits_per_game=pg('pass_tackles'),all_sacks_allowed_per_game=avg([g['sacks'] for g in gg]),pfr_pressure_games=len(pres),pfr_pressures_per_100_pass_attempts_plus_sacks=div(100*sum(g['pressure'] for g in pres),passplays),schedule_adjusted_tackle_index=div(100*other_obs,other_expected)))
                # Legacy columns remain exactly as before; covered metrics use only games
                # with positive snaps from the published subgroup. Absent observations are null.
                applicable=[g for g in gg if g['coverage'][group]['comparable']]
                cc=[g['coverage'][group] for g in gg]
                count=len(applicable)
                coverage=metrics[-1]
                coverage.update(total_team_games=n,comparable_classified_games=count,
                    full_classification_games=sum(c['status']=='full' for c in cc),
                    partial_classification_games=sum(c['status']=='partial' for c in cc),
                    absent_classification_games=n-count,
                    classification_coverage='absent' if not count else 'full' if all(c['status']=='full' for c in cc) else 'partial',
                    unclassified_broad_tackle_credits=sum(c['unclassified_broad_tackles'] for c in cc),
                    unknown_snap_player_games=sum(c['unknown_snap_players'] for c in cc),
                    comparable_offensive_plays=sum(g['plays'] for g in applicable),
                    covered_combined_tackles_per_game=avg([g['pos'][group]['tackles'] for g in applicable]),
                    covered_tackles_per_100_plays=div(100*sum(g['pos'][group]['tackles'] for g in applicable),sum(g['plays'] for g in applicable)),
                    covered_sacks_per_game=avg([g['pos'][group]['sacks'] for g in applicable]),
                    comparable_pass_attempts_plus_sacks=sum(g['pass_attempts']+g['sacks'] for g in applicable),
                    covered_sacks_per_100_pass_attempts_plus_sacks=div(100*sum(g['pos'][group]['sacks'] for g in applicable),sum(g['pass_attempts']+g['sacks'] for g in applicable)))
    for group in groups:
        for w in ['season','last3','last5']:
            a=[x for x in metrics if x['position_group']==group and x['window']==w]
            assert len(a)==32
            for x in a:
                for k,field in [('combined_tackles_per_game','tackle_rank'),('tackles_per_100_plays','tackle_rate_rank'),('sacks_per_game','sack_rank')]:
                    x[field]=1+sum(r[k]>x[k]+1e-8 for r in a)
                for k,field in [('covered_combined_tackles_per_game','covered_tackle_rank'),('covered_tackles_per_100_plays','covered_tackle_rate_rank'),('covered_sacks_per_game','covered_sack_rank'),('covered_sacks_per_100_pass_attempts_plus_sacks','covered_sack_rate_rank')]:
                    x[field]=None if x[k] is None else 1+sum(r[k] is not None and r[k]>x[k]+1e-8 for r in a)
    by=collections.defaultdict(list)
    for p in d['players']:
        if p['week']<=cutoff:by[p['id']].append(p)
    players=[]
    for id,seq in sorted(by.items()):
        seq=sorted(seq,key=lambda p:(p['week'],p['game']));p=seq[-1];team=p['team']
        hist=[q for q in seq if q['team']==team]
        for window,size in [('season',99),('last3',3),('last5',5)]:
            team_games=sorted(games[team],key=lambda x:x['week'])[-size:];weeks={g['week'] for g in team_games}
            records=[q for q in hist if q['week'] in weeks]
            # Not every missing player record is a true zero. Active-game averages explicitly distinguish known defensive snaps.
            active=[q for q in records if (q['snaps'] is not None and q['snaps']>0)]
            missing=[q for q in records if q['snaps'] is None]
            n=len(active);snaps=sum(q['snaps'] for q in active)
            pres=[q for q in active if q.get('pressures') is not None]
            players.append(dict(season=d['season'],target_week=target,through_week=cutoff,gsis_id=id,player_name=p['name'],latest_observed_team=team,scheduled_opponent=opp.get(team),last_recorded_week=p['week'],position=p['position'],position_group=p['group'],position_subgroup=p['sub'],window=window,team_games=len(team_games),defensive_active_games=n,recorded_games=len(records),snap_unknown_games=len(missing),mean_defensive_snaps=avg([q['snaps'] for q in active]),mean_defensive_snap_pct=avg([q['snap_pct'] for q in active]),combined_tackles_per_active_game=avg([q['tackles'] for q in active]),tackles_per_100_defensive_snaps=div(100*sum(q['tackles'] for q in active),snaps),primary_solo_per_active_game=avg([q['solo']+q['primary_assisted'] for q in active]),assists_per_active_game=avg([q['assists'] for q in active]),sacks_per_active_game=avg([q['sacks'] for q in active]),qb_hits_per_active_game=avg([q['hits'] for q in active]),tfl_per_active_game=avg([q['tfl'] for q in active]),interceptions_per_active_game=avg([q['interceptions'] for q in active]),passes_defended_per_active_game=avg([q['pd'] for q in active]),forced_fumbles_per_active_game=avg([q['ff'] for q in active]),pfr_pressure_games=len(pres),pfr_pressures_per_active_game=avg([q['pressures'] for q in pres])))
            meta=d['designations'].get(id,{})
            ng=meta.get('ngs_position_group');np=meta.get('ngs_position')
            role={'EDGE':'DE','INTERIOR_LINE':'DT','CB':'CB','SLOT_CB':'CB','SAFETY':'S','HIGH_SAFETY':'S'}.get(np)
            # Current labels are context only. They must never reclassify historical records.
            compatible=('unknown' if not ng or ng not in ('LB','DL','DB') else
                'group_conflict' if ng!=p['group'] else
                'subgroup_conflict' if p['sub'] and role and p['sub']!=role else
                'exact_code_compatible' if p['sub'] and p['sub']==role or ng=='LB' and np in ('MLB','OLB','LB') else 'broad_only')
            players[-1].update(ngs_position_group=ng,ngs_position=np,ngs_last_season=meta.get('ngs_last_season'),
                designation_source=ds['source'],designation_source_sha256=ds['sha256'],
                designation_snapshot_timestamp=ds['file_observed_at_utc'],designation_compatibility=compatible)
            # PFR supplies blitz counts, not all pass-rush snaps. Never infer the latter.
            blitz=[q['pfr_times_blitzed'] for q in active if q.get('pfr_times_blitzed') is not None]
            players[-1].update(pfr_blitz_games=len(blitz),pfr_blitzes_total=sum(blitz) if blitz else None,
                pfr_blitzes_per_observed_active_game=avg(blitz))
    # Explicit cutoff guards; no proprietary content or current-game outcomes.
    assert all(x['through_week']==cutoff for x in metrics+players)
    assert len({(x['gsis_id'],x['window']) for x in players})==len(players)
    assert len({(x['offense_team'],x['position_group'],x['window']) for x in metrics})==len(metrics)
    csvwrite(out/'opponents.csv',metrics);csvwrite(out/'players.csv',players)
    if sched:csvwrite(out/'schedule.csv',[dict(season=d['season'],week=g['week'],game_id=g['id'],away_team=g['away'],home_team=g['home'],date_et=g['date'],time_et=g['time']) for g in sched])
    else:(out/'schedule.csv').write_text('season,week,game_id,away_team,home_team,date_et,time_et\n')
    files={f:{'sha256':sha(out/f),'bytes':(out/f).stat().st_size,'rows':len(list(csv.DictReader((out/f).open())))} for f in ['opponents.csv','players.csv','schedule.csv']}
    version=hashlib.sha256(json.dumps([d['version'],sha(Path(__file__)),cutoff,target,files],sort_keys=True).encode()).hexdigest()
    prefix=f'matchup-data/snapshots/{d["season"]}/week-{target if target is not None else "final"}/{version}'
    receipt=dict(schema_version=1,coverage_schema_version=1,pass_rush_context_schema_version=1,designation_source=ds,export_version=version,database_version=d['version'],data_generated_at_utc=d['generated'],season=d['season'],target_week=target,through_week=cutoff,first_kickoff_et=first_iso,pre_first_kickoff=is_prekickoff,source_files=[dict(key=s['key'],url=s['url'],sha256=s['sha256']) for s in d['sources']],license='Original derived summary statistics from nflverse (CC BY 4.0 where applicable) and publicly distributed PFR snap/advanced statistics via nflverse; attribute nflverse and PFR; source-specific terms apply. No paid analyst, private LOG, or raw provider exports.',method='See matchup-data/MUSE-HANDOFF.md. Descriptive context only; not a validated projection.',qa=d['qa'],snapshot_path=prefix,files={name:dict(meta,path=prefix+'/'+name) for name,meta in files.items()})
    (out/'latest.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=True)+'\n')
    assert all(sha(out/k)==v['sha256'] for k,v in receipt['files'].items())
    print(json.dumps(dict(export_version=version,prefix=prefix,target=target,cutoff=cutoff,pre=is_prekickoff,files=files),indent=2))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--snapshot',type=Path,default=ROOT/'output/snapshot.json');a.add_argument('--out',type=Path,default=ROOT/'output/muse');args=a.parse_args();export(args.snapshot,args.out)
