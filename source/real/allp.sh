#!/bin/sh
cd /home/claude/real
for k in street_day palace_day room_night desert_eve camp_day camp_night field_day road_day temple_day room_day palace_night garden_eve mount_day mount_eve desert_night desert_day field_eve gate_day temple_night pasture_day shore_day shore_eve garden_day street_night prison_night battle_eve heaven_day mount_storm road_eve river_day camp_eve pasture_dawn ruins_eve pasture_night field_night street_eve; do ./run.sh plates.py $k >> /tmp/pf.log 2>&1; done
echo ALLP >> /tmp/pf.log
