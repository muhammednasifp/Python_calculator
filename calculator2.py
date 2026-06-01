class Node:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class ExpressionParser:

    def __init__(self, expression):

        self.expression = expression

    def tokenize(self):

        tokens = []
        number = ""

        for ch in self.expression:

            if ch == " ":
                continue

            if ch.isdigit():
                number += ch

            else:

                if number:
                    tokens.append(int(number))
                    number = ""

                tokens.append(ch)

        if number:
            tokens.append(int(number))

        return tokens

    def precedence(self, operator):

        if operator in "+-":
            return 1

        if operator in "*/":
            return 2

        return 0

    def build_subtree(self, numbers, operators):

        operator = operators.pop()

        right = numbers.pop()
        left = numbers.pop()

        node = Node(operator)

        node.left = left
        node.right = right

        numbers.append(node)

    def parse(self):

        tokens = self.tokenize()

        numbers = []
        operators = []

        for token in tokens:

            if isinstance(token, int):

                numbers.append(Node(token))

            else:

                while (
                    operators and
                    self.precedence(operators[-1]) >= self.precedence(token)
                ):
                    self.build_subtree(numbers, operators)

                operators.append(token)

        while operators:
            self.build_subtree(numbers, operators)

        return numbers[0]

    def evaluate(self, node):

        if isinstance(node.value, int):
            return node.value

        left = self.evaluate(node.left)
        right = self.evaluate(node.right)

        if node.value == '+':
            return left + right

        if node.value == '-':
            return left - right

        if node.value == '*':
            return left * right

        if node.value == '/':
            return left / right

    def solve(self):

        root = self.parse()
        
        print("Result:", self.evaluate(root))


expression = input("Enter expression: ")

parser = ExpressionParser(expression)

parser.solve()