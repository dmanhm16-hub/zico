S=/home/user/zico/studio/cong-cu/lam-viec/cu; bash $S/ghepot.sh; timeout ${TG:-118} bash $S/tot2.sh "$@" 2>&1 | head -20; ls -la $3
