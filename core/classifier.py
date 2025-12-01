# bigdata_q_scheduler/core/classifier.py
import numpy as np
from scipy.interpolate import interp1d

class Classifier:
    def __init__(self, threshold=0.5):
        self.job_dictionary = {}
        self.classes = {}
        self.threshold = threshold

    def _normalize_curve(self, data_list, target_length=100):
        """리스트 데이터를 고정 길이의 numpy array로 정규화"""
        if not data_list:
            return np.zeros(target_length)
        
        # 시간 축 정규화 (보간)
        x_old = np.linspace(0, 1, len(data_list))
        x_new = np.linspace(0, 1, target_length)
        f = interp1d(x_old, data_list, kind='linear')
        new_data = f(x_new)
        
        # 값 정규화 (Max값 기준 0~1)
        max_val = np.max(new_data)
        if max_val > 0:
            return new_data / max_val
        return new_data

    def calculate_distance(self, job_curve, class_curve):
        """유클리드 거리 계산"""
        # numpy array 연산
        return np.sqrt(np.sum((job_curve - class_curve) ** 2))

    def classify_job(self, job_id, cpu_raw, mem_raw):
        """
        job_id: 잡 이름
        cpu_raw, mem_raw: 프로파일링된 원본 리스트 데이터
        """

        # 데이터 정규화 수행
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
        
        # 새로운 클래스 생성
        new_class_id = len(self.classes) + 1
        self.classes[new_class_id] = (cpu_curve, mem_curve)
        self.job_dictionary[job_id] = new_class_id
        return new_class_id