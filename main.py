class Fibonacci:
    def __init__(self):
        self.limit = None
        self.sequence = [0, 1]

    def get_limit(self):
        while True:
            try:
                self.limit = int(input("Fibonacci ketma-ketligi uchun chegarani kiriting: "))
                if self.limit <= 0:
                    print("Chegara musbat son bo'lishi kerak.")
                else:
                    break
            except ValueError:
                print("Iltimos, to'g'ri son kiriting.")

    def generate_sequence(self):
        while self.sequence[-1] + self.sequence[-2] <= self.limit:
            self.sequence.append(self.sequence[-1] + self.sequence[-2])

    def print_sequence(self):
        print(f"Fibonacci ketma-ketligi {self.limit} gacha:")
        for i, fib_num in enumerate(self.sequence):
            print(f"{i+1}-had: {fib_num}")

    def get_nth_fibonacci(self):
        n = int(input("Qaysi hadni bilmoqchisiz: "))
        if n <= len(self.sequence):
            print(f"{n}-had: {self.sequence[n-1]}")
        else:
            print("Kiritilgan had soni ketma-ketlik uzunligidan oshib ketdi.")

def main():
    fib = Fibonacci()
    fib.get_limit()
    fib.generate_sequence()
    fib.print_sequence()
    while True:
        print("\n1. Ketma-ketlikni bosqichma-bosqich chiqarish\n2. Qaysi hadni bilish\n3. Dasturni to'xtatish")
        choice = input("Tanlang: ")
        if choice == "1":
            fib.print_sequence()
        elif choice == "2":
            fib.get_nth_fibonacci()
        elif choice == "3":
            break
        else:
            print("Iltimos, to'g'ri tanlovni kiriting.")

if __name__ == "__main__":
    main()