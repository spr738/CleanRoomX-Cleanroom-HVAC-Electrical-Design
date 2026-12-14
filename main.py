import csv, json
from pathlib import Path
from cleanroomx import Room, pressure_cascade_check

BASE = Path(__file__).parent
data = json.loads((BASE/'data/rooms.json').read_text(encoding='utf-8'))
rooms = [Room(**item) for item in data['rooms']]
for room in rooms:
    room.validate()
out = BASE/'output'
out.mkdir(exist_ok=True)
with (out/'room_schedule.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['room','area_m2','volume_m3','ach','airflow_m3_h','airflow_l_s','sensible_load_kw','specific_load_w_m2','target_pressure_pa'])
    writer.writeheader()
    for r in rooms:
        writer.writerow({'room':r.name,'area_m2':round(r.length_m*r.width_m,2),'volume_m3':round(r.volume_m3,2),'ach':r.ach,'airflow_m3_h':round(r.airflow_m3_h,1),'airflow_l_s':round(r.airflow_l_s,1),'sensible_load_kw':r.sensible_load_kw,'specific_load_w_m2':round(r.specific_load_w_m2,1),'target_pressure_pa':r.target_pressure_pa})
(out/'pressure_cascade.json').write_text(json.dumps(pressure_cascade_check(rooms), indent=2), encoding='utf-8')
print(f"Generated {out/'room_schedule.csv'} and pressure_cascade.json")
for r in rooms:
    print(f"{r.name}: {r.airflow_m3_h:.1f} m3/h ({r.airflow_l_s:.1f} L/s)")