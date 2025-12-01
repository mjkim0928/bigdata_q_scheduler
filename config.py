# bigdata_q_scheduler/config.py
import os

def setup_environment():
    hadoop_home = "/home/<사용자명>/Hadoop/Install/hadoop-3.3.1"
    os.environ["HADOOP_HOME"] = hadoop_home
    # 기존 PATH 환경변수에 하둡 bin과 sbin 경로를 추가합니다.
    # current_path = os.environ.get("PATH", "")
    os.environ["PATH"] = os.environ["PATH"] + os.pathsep + os.path.join(hadoop_home, "bin") + os.pathsep + os.path.join(hadoop_home, "sbin")
    # os.environ = (os.environ["PATH"] + os.pathsep + 
    #                       os.path.join(hadoop_home, "bin") + os.pathsep + 
    #                       os.path.join(hadoop_home, "sbin"))
    return hadoop_home

# 잡 정의 (Job Definitions)
JOBS = {
    'terasort': {
        'jar': '$HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.3.1.jar',
        'class': 'terasort',
        'args': ['/user/<사용자명>/terasort_input', '/user/<사용자명>/terasort_output']
    },
    'wordcount': {
        'jar': '$HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.3.1.jar',
        'class': 'wordcount',
        'args': ['/user/<사용자명>/wordcount_input', '/user/<사용자명>/wordcount_output']
    },
    'pi': {
        'jar': '$HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.3.1.jar',
        'class': 'pi',
        'args': ['8', '100000']
    }
}

RM_HOST = "http://localhost:8088"  # ResourceManager 주소