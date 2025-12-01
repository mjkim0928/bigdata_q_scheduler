import os

def setup_environment():
    hadoop_home = "/home/<사용자명>/Hadoop/Install/hadoop-3.3.1"
    os.environ["HADOOP_HOME"] = hadoop_home
    os.environ["PATH"] = os.environ["PATH"] + os.pathsep + os.path.join(hadoop_home, "bin") + os.pathsep + os.path.join(hadoop_home, "sbin")

    return hadoop_home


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

RM_HOST = "http://localhost:8088"