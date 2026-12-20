#!/usr/bin/env python3
import json
d=json.load(open('/workspace/profiler/data/consensus_board_2027.json'))
P=d['prospects']
L=['# 2027 NFL Draft: Radio-Ready Scouting Reports','',
'Profiler Consensus Big Board (Top 300), updated Saturday, Dec 19, 2026. Averages from 23 big boards and 19 mock drafts. Ranks reflect the 300-player edition, which uses a depth-adjusted consensus score.','',
'| Rank | Pos Rank | Player | Pos | School | Avg Board | Avg Mock | Range |','|---|---|---|---|---|---|---|---|']
for p in P[:25]:
    L.append(f"| {p['consensus_rank']} | {p['position_rank']} | {p['name']} | {p['position']} | {p['school']} | {p['avg_big_board']} | {p['avg_mock'] if p['avg_mock'] is not None else 'N/A'} | {p['projected_range']} |")
L.append('')
for p in P:
    if 'scouting_report' not in p: continue
    s=p['scouting_report']
    L+= [f"## No. {p['consensus_rank']}: {p['name']}, {p['position']}, {p['school']}",'',
         f"**Profile:** {p['height']}, {p['weight']} lbs | {p['class_year']} | {p['position_rank']} | Status: {p['draft_status']}",'',
         f"**Production:** {s['production']}",'','**Strengths**']
    L+= [f'- {x}' for x in s['strengths']]
    L+= ['','**Weaknesses**']
    L+= [f'- {x}' for x in s['weaknesses']]
    L+= ['',f"**Scheme fit / projection:** {s['scheme_fit']}",'']
    am=p['avg_mock'] if p['avg_mock'] is not None else 'N/A'
    L.append(f"**Draft range:** {p['projected_range']} | Avg big board: {p['avg_big_board']} ({p['big_boards_counted']} boards) | Avg mock: {am} ({p['mocks_counted']} mocks)")
    if s.get('note'): L+=['',f"**Note:** {s['note']}"]
    L.append('')
open('/workspace/profiler/reports/top_prospects_2027.md','w').write('\n'.join(L))
print('reports', sum('scouting_report' in p for p in P))
