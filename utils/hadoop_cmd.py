# bigdata_q_scheduler/utils/hadoop_cmd.py
import subprocess
import os
import re

def get_hadoop_command(job_name, job_conf):
    """하둡 실행 명령어를 리스트 형태로 반환"""
    hadoop_home = os.environ["HADOOP_HOME"]
    jar_path = job_conf['jar'].replace('$HADOOP_HOME', hadoop_home)
    
    cmd = ["yarn", "jar", jar_path, job_conf['class']] + job_conf['args']
    return cmd

def run_job_blocking(job_name, job_conf):
    """사용자가 제공한 방식의 Blocking 실행 (최종 비교용)"""
    cmd = get_hadoop_command(job_name, job_conf)
    print(f"--- Executing {job_name} (Blocking) ---")
    try:
        # shell=False 권장, 환경변수는 os.environ 상속
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"{job_name} Output Snippet:", result.stdout[:200])
        return True
    except subprocess.CalledProcessError as e:
        print(f"명령 실행 실패 ({job_name}):", e)
        print("Stderr:", e.stderr)
        return False
    except FileNotFoundError:
        print("hadoop 명령을 찾을 수 없습니다.")
        return False

def run_job_async(job_name, job_conf):
    """프로파일링을 위한 Non-blocking 실행"""
    cmd = get_hadoop_command(job_name, job_conf)
    print(f"--- Executing {job_name} (Async for Profiling) ---")
    try:
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return process
    except Exception as e:
        print(f"실행 실패: {e}")
        return None