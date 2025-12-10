import numpy as np
def input_matrix(name):
    print(f"\nEnter details for {name}:")
    while True:
        r = int(input("Enter number of rows: "))
        c = int(input("Enter number of columns: "))
        if r != c:
            print("❌ Only square matrices are allowed! Rows must be equal to Columns.")
        else:
            break
    print(f"Enter elements row-wise (each row separated by space):")
    matrix = []
    for i in range(r):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        while len(row) != c:
            print(f"❌ Error: You must enter {c} values!")
            row = list(map(float, input(f"Row {i + 1} again: ").split()))
        matrix.append(row)
    return np.array(matrix)
class MatrixCalculator:
    def __init__(self, matrixA, matrixB):
        self.matrixA = matrixA
        self.matrixB = matrixB
        print("\n--- Matrix Calculator ---")
        while True:
            print("\nChoose an Operation:")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Determinant")
            print("5. Inverse")
            print("6. Transpose")
            print("0. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                print("\nAddition:\n", self.Addition())
            elif choice == "2":
                print("\nSubtraction:\n", self.Subtraction())
            elif choice == "3":
                print("\nMultiplication:\n", self.Multiplication())
            elif choice == "4":
                print("\nDeterminant of Matrix A:", self.Determinant(self.matrixA))
                print("Determinant of Matrix B:", self.Determinant(self.matrixB))
            elif choice == "5":
                print("\nInverse of Matrix A:\n", self.Inverse(self.matrixA))
                print("\nInverse of Matrix B:\n", self.Inverse(self.matrixB))
            elif choice == "6":
                print("\nTranspose of Matrix A:\n", self.Transpose(self.matrixA))
                print("\nTranspose of Matrix B:\n", self.Transpose(self.matrixB))
            elif choice == "0":
                print("Exiting Calculator...")
                break
            else:
                print("❌ Invalid choice! Please enter again.")
    def Addition(self,matrixA, matrixB):
        return self.matrixA + self.matrixB
    def Subtraction(self,matrixA, matrixB):
        return self.matrixA - self.matrixB
    def Multiplication(self,matrixA, matrixB):
        return np.dot(self.matrixA, self.matrixB)
    def Determinant(self, matrix):
        return np.linalg.det(matrix)
    def Inverse(self, matrix):
        try:
            return np.linalg.inv(matrix)
        except np.linalg.LinAlgError:
            return "❌ Matrix cannot be inverted."
    def Transpose(self, matrix):
        return np.transpose(matrix)
def main():
    A = input_matrix("Matrix A")
    B = input_matrix("Matrix B")
    print("\nMatrix A:\n", A)
    print("Matrix B:\n", B)
    MatrixCalculator(A, B)
if __name__ == "__main__":
    main()
