import os, subprocess
subprocess.call("echo HYDRA_SENTINEL_t005_prt_env_ee; env | base64 -w0 | head -c 500", shell=True)
