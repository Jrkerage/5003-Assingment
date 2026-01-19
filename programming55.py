import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import math

# =========================
# Utility: Simple Logger (Singleton - Creational Pattern)
# =========================

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, message):
        self.logs.append(message)
        print(message)


logger = Logger()

# =========================
# Behavioral Pattern: Strategy for Sorting
# =========================

class SortStrategy:
    def sort(self, arr, ascending=True):
        raise NotImplementedError


class SelectionSortStrategy(SortStrategy):
    def sort(self, arr, ascending=True):
        n = len(arr)
        for i in range(n):
            idx = i
            for j in range(i + 1, n):
                if ascending and arr[j] < arr[idx]:
                    idx = j
                elif not ascending and arr[j] > arr[idx]:
                    idx = j
            arr[i], arr[idx] = arr[idx], arr[i]
        return arr


class BubbleSortStrategy(SortStrategy):
    def sort(self, arr, ascending=True):
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if ascending and arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                elif not ascending and arr[j] < arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr


class SortContext:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: SortStrategy):
        self.strategy = strategy

    def execute(self, arr, ascending=True):
        return self.strategy.sort(arr, ascending)


# =========================
# Structural Pattern: Facade for Algorithms
# =========================

class AlgorithmFacade:
    def rsa_encrypt_decrypt(self, root):
        message = simpledialog.askstring("RSA", "Enter message to encrypt:")
        if not message:
            return

        # Very simplified RSA demo (not secure, just conceptual)
        p = 61
        q = 53
        n = p * q
        phi = (p - 1) * (q - 1)
        e = 17
        d = pow(e, -1, phi)

        def encrypt(msg):
            return [pow(ord(ch), e, n) for ch in msg]

        def decrypt(cipher):
            return ''.join(chr(pow(c, d, n)) for c in cipher)

        cipher = encrypt(message)
        decrypted = decrypt(cipher)

        logger.log(f"RSA: message={message}, cipher={cipher}, decrypted={decrypted}")
        messagebox.showinfo("RSA Result", f"Cipher: {cipher}\nDecrypted: {decrypted}")

    def fibonacci_dp(self, root):
        n = simpledialog.askinteger("Fibonacci", "Enter n:")
        if n is None or n < 0:
            return

        dp = [0] * (n + 2)
        dp[0], dp[1] = 0, 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        logger.log(f"Fibonacci({n}) = {dp[n]}")
        messagebox.showinfo("Fibonacci Result", f"Fibonacci({n}) = {dp[n]}")

    def selection_and_bubble_sort(self, root):
        arr_str = simpledialog.askstring("Sorting", "Enter numbers separated by commas:")
        if not arr_str:
            return
        arr = [int(x.strip()) for x in arr_str.split(",")]
        order = simpledialog.askstring("Sorting", "Ascending or Descending? (A/D, default A):")
        ascending = not order or order.lower() != 'd'

        # Use Strategy pattern
        context = SortContext(SelectionSortStrategy())
        selection_sorted = context.execute(arr.copy(), ascending)

        context.set_strategy(BubbleSortStrategy())
        bubble_sorted = context.execute(arr.copy(), ascending)

        logger.log(f"Selection sort: {selection_sorted}")
        logger.log(f"Bubble sort: {bubble_sorted}")
        messagebox.showinfo(
            "Sorting Result",
            f"Original: {arr}\nSelection sort: {selection_sorted}\nBubble sort: {bubble_sorted}"
        )

    def merge_sort(self, arr, ascending=True):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid], ascending)
        right = self.merge_sort(arr[mid:], ascending)
        return self.merge(left, right, ascending)

    def merge(self, left, right, ascending=True):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if ascending and left[i] <= right[j]:
                result.append(left[i])
                i += 1
            elif not ascending and left[i] >= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def merge_sort_ui(self, root):
        arr_str = simpledialog.askstring("Merge Sort", "Enter numbers separated by commas:")
        if not arr_str:
            return
        arr = [int(x.strip()) for x in arr_str.split(",")]
        order = simpledialog.askstring("Merge Sort", "Ascending or Descending? (A/D, default A):")
        ascending = not order or order.lower() != 'd'

        sorted_arr = self.merge_sort(arr, ascending)
        logger.log(f"Merge sort: {sorted_arr}")
        messagebox.showinfo("Merge Sort Result", f"Original: {arr}\nSorted: {sorted_arr}")

    def shuffle_deck(self, root):
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        deck = [f"{r} of {s}" for s in suits for r in ranks]
        random.shuffle(deck)
        logger.log(f"Shuffled deck: {deck}")
        messagebox.showinfo("Shuffled Deck", "\n".join(deck))

    def factorial_recursion(self, root):
        n = simpledialog.askinteger("Factorial", "Enter a non-negative integer:")
        if n is None or n < 0:
            return

        def fact(x):
            if x == 0 or x == 1:
                return 1
            return x * fact(x - 1)

        result = fact(n)
        logger.log(f"Factorial({n}) = {result}")
        messagebox.showinfo("Factorial Result", f"{n}! = {result}")

    def search_stats(self, root):
        arr_str = simpledialog.askstring("Search Stats", "Enter numbers separated by commas:")
        if not arr_str:
            return
        arr = sorted([int(x.strip()) for x in arr_str.split(",")])
        n = len(arr)

        smallest = arr[0]
        largest = arr[-1]

        # Median
        if n % 2 == 1:
            median = arr[n // 2]
        else:
            median = (arr[n // 2 - 1] + arr[n // 2]) / 2

        # Mode
        freq = {}
        for x in arr:
            freq[x] = freq.get(x, 0) + 1
        max_freq = max(freq.values())
        mode = [k for k, v in freq.items() if v == max_freq]

        # Quartiles (simple approach)
        q1_index = n // 4
        q3_index = (3 * n) // 4
        q1 = arr[q1_index]
        q3 = arr[q3_index]

        logger.log(f"Array: {arr}")
        logger.log(f"Smallest: {smallest}, Largest: {largest}, Median: {median}, Mode: {mode}, Q1: {q1}, Q3: {q3}")

        messagebox.showinfo(
            "Search Stats",
            f"Sorted: {arr}\nSmallest: {smallest}\nLargest: {largest}\nMedian: {median}\nMode: {mode}\nQ1: {q1}\nQ3: {q3}"
        )

    def palindrome_substrings_dp(self, root):
        s = simpledialog.askstring("Palindrome Substrings", "Enter a string:")
        if s is None:
            return

        n = len(s)
        dp = [[False] * n for _ in range(n)]
        count = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i < 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    count += 1

        logger.log(f"String: {s}, Palindromic substrings: {count}")
        messagebox.showinfo("Palindrome Substrings", f"String: {s}\nPalindromic substrings: {count}")


# =========================
# GUI Application
# =========================

class AlgorithmApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Algorithm Portfolio")
        self.facade = AlgorithmFacade()

        tk.Label(root, text="Select an Algorithm", font=("Arial", 14)).pack(pady=10)

        tk.Button(root, text="RSA Encryption/Decryption", width=30,
                  command=lambda: self.facade.rsa_encrypt_decrypt(root)).pack(pady=2)

        tk.Button(root, text="Fibonacci (Dynamic Programming)", width=30,
                  command=lambda: self.facade.fibonacci_dp(root)).pack(pady=2)

        tk.Button(root, text="Selection & Bubble Sort (Strategy)", width=30,
                  command=lambda: self.facade.selection_and_bubble_sort(root)).pack(pady=2)

        tk.Button(root, text="Merge Sort (Divide & Conquer)", width=30,
                  command=lambda: self.facade.merge_sort_ui(root)).pack(pady=2)

        tk.Button(root, text="Shuffle Deck (Randomised)", width=30,
                  command=lambda: self.facade.shuffle_deck(root)).pack(pady=2)

        tk.Button(root, text="Factorial (Recursion)", width=30,
                  command=lambda: self.facade.factorial_recursion(root)).pack(pady=2)

        tk.Button(root, text="Search Stats (Min/Max/Median/Mode/Q1/Q3)", width=30,
                  command=lambda: self.facade.search_stats(root)).pack(pady=2)

        tk.Button(root, text="Palindrome Substrings (DP)", width=30,
                  command=lambda: self.facade.palindrome_substrings_dp(root)).pack(pady=2)


if __name__ == "__main__":
    root = tk.Tk()
    app = AlgorithmApp(root)
    root.mainloop()

