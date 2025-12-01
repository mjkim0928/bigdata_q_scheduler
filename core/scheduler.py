import random

class QScheduler:
    def __init__(self, jobs, classified_jobs, profiles, learning_rate=0.1, discount_factor=0.9):
        self.jobs = jobs
        self.classified_jobs = classified_jobs
        self.profiles = profiles
        self.q_table = {}
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor

    def initialize_q_table(self, states, actions):
        for state in states:
            if state not in self.q_table:
                self.q_table[state] = {action: 0 for action in actions}

    def _get_state(self, sequence):
            return "".join([str(self.classified_jobs.get(job, "U")) for job in sequence])    

    def choose_action(self, state, valid_actions, epsilon=0.1):
        if random.uniform(0, 1) < epsilon:
            return random.choice(valid_actions)
        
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
        for episode in range(episodes):
            current_sequence = []
            current_jobs = self.jobs.copy()
            current_time = 0.0
            state = self._get_state(current_sequence)
            
            while current_jobs:
                valid_actions = [job for job in current_jobs] + ["wait"]
                
                action = self.choose_action(state, valid_actions, epsilon=0.1)

                if action == "wait":
                    start_wait = current_time
                    current_time += 1.0
                    end_wait = current_time
                    reward = -(end_wait - start_wait)

                    next_sequence = current_sequence
                else:
                    reward = 0
                    job_duration = self.profiles[action].get("elapsed", 0)
                    current_time += job_duration
                    current_jobs.remove(action)
                    next_sequence = current_sequence + [action]
                
                next_state = self._get_state(next_sequence)

                next_valid_actions = [j for j in current_jobs] + ["wait"] if current_jobs else ["wait"]
                
                self.update_q_value(state, action, reward, next_state, next_valid_actions)
                
                if action!= "wait":
                    state = next_state
                    current_sequence = next_sequence

    def schedule_jobs(self):
        schedule = []
        current_jobs = self.jobs.copy()
        current_sequence = []

        state = self._get_state(current_sequence)
        
        while current_jobs:
            valid_actions = [job for job in current_jobs] + ["wait"]

            action = self.choose_action(state, valid_actions, epsilon=0)
            
            if action!= "wait":
                schedule.append(action)
                current_jobs.remove(action)
                current_sequence.append(action)
                state  = self._get_state(current_sequence)
            else:

                if current_jobs:
                    forced_job = current_jobs
                    schedule.append(forced_job)
                    current_jobs.remove(forced_job)
                    current_sequence.append(forced_job)
                    state = self._get_state(current_sequence)
                    
        return schedule