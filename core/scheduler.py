# bigdata_q_scheduler/core/scheduler.py
import random

class QScheduler:
    def __init__(self, jobs, classified_jobs, learning_rate=0.1, discount_factor=0.9):
        self.jobs = jobs  # job 이름 리스트
        self.classified_jobs = classified_jobs
        self.q_table = {}
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor

    def initialize_q_table(self, states, actions):
        for state in states:
            if state not in self.q_table:
                self.q_table[state] = {action: 0 for action in actions}

    def _get_state(self, sequence):
            """
            잡 이름의 순서(sequence)를 입력받아 클래스 ID 기반의 상태 문자열로 변환
            예: sequence=['wordcount'], classified_jobs={'wordcount': 1} -> State="1"
            """
            return "".join([str(self.classified_jobs.get(job, "U")) for job in sequence])    

    def choose_action(self, state, valid_actions, epsilon=0.1):
        # 엡실론-그리디 정책
        if random.uniform(0, 1) < epsilon:
            return random.choice(valid_actions)
        
        # Q-Table에 상태가 없으면 초기화 (동적 확장)
        if state not in self.q_table:
            self.q_table[state] = {a: 0 for a in valid_actions}
            
        return max(valid_actions, key=lambda action: self.q_table[state].get(action, 0))

    def update_q_value(self, state, action, reward, next_state, valid_actions):
        if state not in self.q_table:
             self.q_table[state] = {a: 0 for a in valid_actions}
             
        if next_state not in self.q_table:
            self.q_table[next_state] = {a: 0 for a in valid_actions}
            
        max_next_q = max(self.q_table[next_state].values(), default=0)
        self.q_table[state][action] += self.learning_rate * (
            reward + self.discount_factor * max_next_q - self.q_table[state][action]
        )

    def train(self, episodes=100):
        """
        Q-Learning 학습 루프
        실제 환경에서는 실행 시간이 Reward가 되지만, 
        여기서는 사용자 코드 예시를 따라 완료 시 +10 보상을 부여하여
        작업을 모두 완료하는 경로를 학습함.
        """
        for episode in range(episodes):
            current_sequence = []
            current_jobs = self.jobs.copy()

            state = self._get_state(current_sequence)
            
            while current_jobs:
                valid_actions = [job for job in current_jobs] + ["wait"]
                
                # Epsilon 탐험 적용
                action = self.choose_action(state, valid_actions, epsilon=0.1)
                
                if action == "wait":
                    reward = -1
                    next_sequence = current_sequence # wait하면 상태 유지
                else:
                    reward = 10  # 작업 완료 보상
                    current_jobs.remove(action)
                    next_sequence = current_sequence + [action]
                
                next_state = self._get_state(next_sequence)
                # 다음 단계의 유효 액션 (Q값 업데이트용)
                next_valid_actions = [j for j in current_jobs] + ["wait"] if current_jobs else ["wait"]
                
                self.update_q_value(state, action, reward, next_state, next_valid_actions)
                
                # 상태 전이
                if action!= "wait":
                    state = next_state
                    current_sequence = next_sequence

    def schedule_jobs(self):
        """학습된 Q-Table을 기반으로 최적 스케줄링 도출"""
        schedule = []
        current_jobs = self.jobs.copy()
        current_sequence = []

        state = self._get_state(current_sequence)
        
        while current_jobs:
            valid_actions = [job for job in current_jobs] + ["wait"]
            # 실제 스케줄링 시에는 탐험(epsilon) 없이 최적값 선택 (epsilon=0)
            action = self.choose_action(state, valid_actions, epsilon=0)
            
            if action!= "wait":
                schedule.append(action)
                current_jobs.remove(action)
                current_sequence.append(action)
                state  = self._get_state(current_sequence)
            else:
                # wait가 선택되면 루프 방지를 위해 남은 잡 중 하나 강제 선택 (혹은 skip)
                if current_jobs:
                    forced_job = current_jobs
                    schedule.append(forced_job)
                    current_jobs.remove(forced_job)
                    current_sequence.append(forced_job)
                    state = self._get_state(current_sequence)
                    
        return schedule