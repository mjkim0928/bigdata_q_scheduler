import sys
import os
import time
import random
from config import setup_environment, JOBS
from utils.hadoop_cmd import run_job_async, run_job_blocking
from core.profiler import JobProfiler
from core.classifier import Classifier
from core.scheduler import QScheduler

def main():
    print("=== 1. 환경 설정 ===")
    setup_environment()
    
    job_names = ['wordcount', 'terasort', 'pi']
    profiles = {}

    print("\n=== 2. 잡 리소스 프로파일링 & 데이터 수집 ===")
    os.system("hdfs dfs -rm -r -f /user/<사용자명>/terasort_output")
    os.system("hdfs dfs -rm -r -f /user/<사용자명>/wordcount_output")

    for job in job_names:
        print(f"Profiling {job}...")
        profiler = JobProfiler()
        
        process = run_job_async(job, JOBS[job])
        if process:
            profiler.monitor(process)
            profiles[job] = profiler.get_profile()
            
            if job!= 'pi':
                out_path = JOBS[job]['args'][1]
                os.system(f"hdfs dfs -rm -r -f {out_path}")
        else:
            print(f"Failed to start {job}")
            sys.exit(1)

    print("\n=== 3. 유사 잡 분류 (Classifier) ===")
    classifier = Classifier(threshold=0.5)
    classified_jobs = {}
    
    for job in job_names:
        p_data = profiles[job]
        c_id = classifier.classify_job(job, p_data['cpu'], p_data['memory'])
        classified_jobs[job] = c_id
        
    print("Job Classification Results:", classified_jobs)

    print("\n=== 4. Q-Scheduler 학습 및 최적 스케줄링 도출 ===")
    q_scheduler = QScheduler(job_names, classified_jobs, profiles)
    
    q_scheduler.initialize_q_table(states=[""], actions=job_names + ["wait"])
    
    print("Training Q-Scheduler...")
    q_scheduler.train(episodes=500)
    
    optimal_schedule = q_scheduler.schedule_jobs()
    print("Optimal Job Schedule by Q-Learning:", optimal_schedule)

    random_schedule = random.sample(optimal_schedule, len(optimal_schedule))
    
    print("\n=== 5. 실제 실행 및 결과 비교 (Execution & Comparison) ===")
    
    def execute_sequence(sequence, label):
        print(f"\n--- Running Sequence [{label}]: {sequence} ---")
        start_t = time.time()
        for job in sequence:
            if job!= 'pi':
                out_path = JOBS[job]['args'][1]
                os.system(f"hdfs dfs -rm -r -f {out_path}")
            
            run_job_blocking(job, JOBS[job])
            
        duration = time.time() - start_t
        print(f"[{label}] Total Duration: {duration:.2f} seconds")
        return duration

    t_opt = execute_sequence(optimal_schedule, "Optimal (Q-Scheduler)")

    t_random = execute_sequence(random_schedule, "random Case")

    print("\n=== 최종 결과 요약 ===")
    print(f"Optimal Time: {t_opt:.2f}s")
    print(f"random Time:   {t_random:.2f}s")
    print(f"Improvement:  {t_random - t_opt:.2f}s ({(t_random - t_opt)/t_random*100:.1f}%)")

if __name__ == "__main__":
    main()