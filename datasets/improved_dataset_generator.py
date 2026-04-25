"""
Improved Dataset Generator with Better Feature Engineering
"""

import os
import random
import pandas as pd
import numpy as np
from datetime import datetime
import ast
import re
import difflib

class ImprovedDatasetGenerator:
    
    def __init__(self, output_path='datasets/improved_training_data.csv'):
        self.output_path = output_path
        self.samples = []
        
        # More realistic Python templates
        self.python_templates = {
            'sorting': [
                """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
""",
                """
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
""",
                """
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
""",
                """
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
""",
                """
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
""",
            ],
            'searching': [
                """
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
""",
                """
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
""",
            ],
            'strings': [
                """
def reverse_string(s):
    return s[::-1]
""",
                """
def is_palindrome(s):
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]
""",
                """

""",
            ],
            'math': [
                """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
""",
                """
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)
""",
                """
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
""",
            ],
        }
    
    def create_realistic_variation(self, code, similarity_level):
        """
        Create more realistic variations based on similarity level
        similarity_level: 'identical', 'very_high', 'high', 'medium', 'low', 'very_low', 'unrelated'
        """
        
        if similarity_level == 'identical':
            return code, 1.0
        
        elif similarity_level == 'very_high':
            # Minor whitespace and comment changes (95-99% similar)
            modified = code
            if random.random() < 0.5:
                lines = code.split('\n')
                modified_lines = []
                for line in lines:
                    modified_lines.append(line)
                    if 'def ' in line:
                        modified_lines.append('    # Function implementation')
                modified = '\n'.join(modified_lines)
            
            # Add extra blank lines
            modified = modified.replace('\n', '\n\n' if random.random() < 0.3 else '\n')
            return modified, random.uniform(0.95, 0.99)
        
        elif similarity_level == 'high':
            # Variable renaming only (85-94% similar)
            var_map = {
                'arr': random.choice(['array', 'lst', 'items', 'data']),
                'n': random.choice(['length', 'size', 'count']),
                'i': random.choice(['idx', 'index', 'pos']),
                'j': random.choice(['jdx', 'j_idx', 'counter']),
                'target': random.choice(['value', 'key', 'search_val']),
                'left': random.choice(['low', 'start', 'begin']),
                'right': random.choice(['high', 'end', 'finish']),
            }
            
            modified = code
            for old, new in var_map.items():
                modified = re.sub(r'\b' + old + r'\b', new, modified)
            
            return modified, random.uniform(0.85, 0.94)
        
        elif similarity_level == 'medium':
            # Variable renaming + some logic changes (70-84% similar)
            modified = code
            
            # Rename variables
            var_map = {
                'arr': 'data_list',
                'n': 'data_size',
                'i': 'outer_idx',
                'j': 'inner_idx',
            }
            for old, new in var_map.items():
                modified = re.sub(r'\b' + old + r'\b', new, modified)
            
            # Change some operators
            modified = modified.replace('range(n)', 'range(0, n)')
            modified = modified.replace('arr[j]', 'data_list[inner_idx]')
            
            return modified, random.uniform(0.70, 0.84)
        
        elif similarity_level == 'low':
            # Different algorithm for same problem (40-69% similar)
            if 'bubble' in code:
                # Return selection sort instead
                return """
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
""", random.uniform(0.40, 0.69)
            
            elif 'binary_search' in code:
                return """
def linear_search(lst, val):
    for idx in range(len(lst)):
        if lst[idx] == val:
            return idx
    return -1
""", random.uniform(0.40, 0.69)
            
            return code, 0.50
        
        elif similarity_level == 'very_low':
            # Completely different functionality (10-39% similar)
            return """
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)
""", random.uniform(0.10, 0.39)
        
        else:  # unrelated
            # Completely different (0-9% similar)
            return """
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
""", random.uniform(0.0, 0.09)
    
    def calculate_features(self, code1, code2, true_similarity):
        """Calculate realistic features"""
        
        # Token similarity
        tokens1 = set(re.findall(r'\b\w+\b', code1.lower()))
        tokens2 = set(re.findall(r'\b\w+\b', code2.lower()))
        token_sim = len(tokens1 & tokens2) / len(tokens1 | tokens2) if (tokens1 | tokens2) else 0
        
        # Structural similarity
        funcs1 = len(re.findall(r'\bdef\s+\w+', code1))
        funcs2 = len(re.findall(r'\bdef\s+\w+', code2))
        classes1 = len(re.findall(r'\bclass\s+\w+', code1))
        classes2 = len(re.findall(r'\bclass\s+\w+', code2))
        loops1 = len(re.findall(r'\b(for|while)\b', code1))
        loops2 = len(re.findall(r'\b(for|while)\b', code2))
        
        structural_sim = 1.0 - abs(funcs1 - funcs2) / max(funcs1, funcs2, 1)
        
        # AST similarity
        try:
            tree1 = ast.parse(code1)
            tree2 = ast.parse(code2)
            nodes1 = [type(node).__name__ for node in ast.walk(tree1)]
            nodes2 = [type(node).__name__ for node in ast.walk(tree2)]
            ast_sim = difflib.SequenceMatcher(None, nodes1, nodes2).ratio()
        except:
            ast_sim = 0.5
        
        # Identical segments
        lines1 = [l.strip() for l in code1.split('\n') if l.strip()]
        lines2 = [l.strip() for l in code2.split('\n') if l.strip()]
        identical_count = sum(1 for l in lines1 if l in lines2)
        
        # Near identical segments
        near_identical_count = 0
        for l1 in lines1:
            for l2 in lines2:
                if l1 != l2 and difflib.SequenceMatcher(None, l1, l2).ratio() > 0.8:
                    near_identical_count += 1
                    break
        
        # Metrics
        loc_diff = abs(len(lines1) - len(lines2))
        complexity1 = code1.count('if ') + code1.count('for ') + code1.count('while ')
        complexity2 = code2.count('if ') + code2.count('for ') + code2.count('while ')
        complexity_diff = abs(complexity1 - complexity2)
        
        avg_len1 = sum(len(l) for l in lines1) / max(len(lines1), 1)
        avg_len2 = sum(len(l) for l in lines2) / max(len(lines2), 1)
        avg_len_diff = abs(avg_len1 - avg_len2)
        
        func_ratio = min(funcs1, funcs2) / max(funcs1, funcs2, 1)
        class_ratio = min(classes1, classes2) / max(classes1, classes2, 1) if (classes1 + classes2) > 0 else 1.0
        
        return {
            'token_similarity': token_sim,
            'structural_similarity': structural_sim,
            'ast_similarity': ast_sim,
            'identical_segments_count': identical_count,
            'near_identical_segments_count': near_identical_count,
            'complexity_difference': complexity_diff,
            'loc_difference': loc_diff,
            'function_count_ratio': func_ratio,
            'class_count_ratio': class_ratio,
            'comment_ratio_difference': 0.1,
            'blank_lines_ratio': 0.1,
            'avg_line_length_difference': avg_len_diff,
            'unique_token_ratio': 0.8,
            'operator_count_ratio': 0.9,
            'operand_count_ratio': 0.85,
            'actual_similarity': true_similarity,
            'is_similar': 1 if true_similarity >= 0.75 else 0,
            'language': 'python'
        }
    
    def generate_samples(self, num_samples=15000):
        """Generate improved dataset"""
        print(f"Generating {num_samples} improved samples...")
        
        # Better distribution
        similarity_distribution = [
            ('identical', 0.05, 1000),
            ('very_high', 0.15, 2500),
            ('high', 0.25, 4000),
            ('medium', 0.20, 3500),
            ('low', 0.20, 2500),
            ('very_low', 0.10, 1500),
            ('unrelated', 0.05, 1000),
        ]
        
        for level, _, count in similarity_distribution:
            for i in range(count):
                # Pick random template
                category = random.choice(list(self.python_templates.keys()))
                template = random.choice(self.python_templates[category])
                
                # Create variation
                modified, true_sim = self.create_realistic_variation(template, level)
                
                # Calculate features
                features = self.calculate_features(template, modified, true_sim)
                self.samples.append(features)
                
                if len(self.samples) % 1000 == 0:
                    print(f"✓ Generated {len(self.samples)}/{num_samples} samples")
        
        print(f"\n✅ Generated {len(self.samples)} samples")
    
    def save_dataset(self):
        """Save improved dataset"""
        os.makedirs(os.path.dirname(self.output_path) or '.', exist_ok=True)
        
        df = pd.DataFrame(self.samples)
        df.to_csv(self.output_path, index=False)
        
        print(f"\n📊 Dataset saved to: {self.output_path}")
        print(f"Total samples: {len(df)}")
        print(f"\n📈 Label Distribution:")
        print(df['is_similar'].value_counts())
        
        print(f"\n📉 Similarity Distribution:")
        print(df['actual_similarity'].describe())
        
        return self.output_path


def main():
    print("="*60)
    print("🚀 Improved Dataset Generator")
    print("="*60)
    
    start = datetime.now()
    
    generator = ImprovedDatasetGenerator()
    generator.generate_samples(num_samples=15000)
    generator.save_dataset()
    
    duration = (datetime.now() - start).total_seconds()
    print(f"\n⏱️  Time: {duration:.2f}s")
    print("\n✅ Run training with:")
    print("   python ml_models/train_advanced_model.py --dataset datasets/improved_training_data.csv --model-type neural_network")
    
    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
