# bigdata_q_scheduler

### env path 지정
```bash
sudo nano /etc/environment
# PATH에 하둡설치경로 추가
PATH="...:<하둡설치경로>/bin:<하둡설치경로>/sbin"
# HADOOP_HOME 추가
HADOOP_HOME="<하둡설치경로>"
```

### 필요패키지 설치
```bash
pip install numpy scipy
```

### git clone
```bash
git clone https://github.com/mjkim0928/bigdata_q_scheduler.git
cd bigdata_q_scheduler
```

### 모든 데몬 실행/중단
```bash
$HADOOP_HOME/sbin/start-all.sh
$HADOOP_HOME/sbin/stop-all.sh
```
### prepare job data
1. Wordcount잡을 위한 데이터 생성
```bash
cd utils
python3 generate_data.py

hdfs dfs -mkdir -p /user/<사용자명>/wordcount_input

hdfs dfs -put input_word.txt /user/<사용자명>/wordcount_input/
```

2. Terasort잡을 위한 데이터 생성
```bash
yarn jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-3.3.1.jar teragen 3000000 '/user/<사용자명>/terasort_input'
```

### run code
```bash
cd ..
python3 main.py
```

### check job result
```bash
# 생성된 wordcount_output, terasort_output 확인
hdfs dfs -ls /user/<사용자명>

# wordcount_output 확인
hdfs dfs -cat /user/<사용자명>/wordcount_output/part-r-00000
# terasort_output 확인
hdfs dfs -cat /user/<사용자명>/terasort_output/part-r-00000
```
