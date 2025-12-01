import numpy as np
from scipy.interpolate import interp1d

class Classifier:
    def __init__(self, threshold=0.5):
        self.job_dictionary = {}
        self.classes = {}
        self.threshold = threshold

    def _normalize_curve(self, data_list, target_length=100):
        if not data_list:
            return np.zeros(target_length)
        
        x_old = np.linspace(0, 1, len(data_list))
        x_new = np.linspace(0, 1, target_length)
        f = interp1d(x_old, data_list, kind='linear')
        new_data = f(x_new)
        
        max_val = np.max(new_data)
        if max_val > 0:
            return new_data / max_val
        return new_data

    def calculate_distance(self, job_curve, class_curve):

        return np.sqrt(np.sum((job_curve - class_curve) ** 2))

    def classify_job(self, job_id, cpu_raw, mem_raw):
        cpu_curve = self._normalize_curve(cpu_raw)
        mem_curve = self._normalize_curve(mem_raw)


        for class_id, (class_cpu, class_mem) in self.classes.items():
            distance = (
                self.calculate_distance(cpu_curve, class_cpu)
                + self.calculate_distance(mem_curve, class_mem)
            ) / 2
            if distance <= self.threshold:
                self.job_dictionary[job_id] = class_id
                return class_id
        
        new_class_id = len(self.classes) + 1
        self.classes[new_class_id] = (cpu_curve, mem_curve)
        self.job_dictionary[job_id] = new_class_id
        return new_class_id