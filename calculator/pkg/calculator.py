class Calculator:
    def __init__(self):
        self.operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        if not expression or expression.isspace():
            return None

        return self._evaluate_expression(expression)

    def _evaluate_expression(self, expression):
        values = []
        operators = []

        tokens = self._tokenize(expression)

        for token in tokens:
            if token.isdigit() or '.' in token:
                values.append(float(token))
            elif token == '(': 
                operators.append(token)
            elif token == ')':
                while operators and operators[-1] != '(': 
                    self._apply_operator(values, operators)
                operators.pop()  # Remove the opening parenthesis
            elif token in self.operators:
                while operators and operators[-1] != '(' and self.precedence.get(operators[-1], 0) >= self.precedence[token]:
                    self._apply_operator(values, operators)
                operators.append(token)
            else:
                raise ValueError(f"Invalid token: {token}")

        while operators:
            if operators[-1] == '(': 
                raise ValueError("Unmatched parenthesis")
            self._apply_operator(values, operators)

        if len(values) != 1:
            raise ValueError("Invalid expression")

        return values[0]

    def _apply_operator(self, values, operators):
        operator = operators.pop()
        if len(values) < 2:
            raise ValueError(f"Not enough operands for operator {operator}")
        b = values.pop()
        a = values.pop()
        values.append(self.operators[operator](a, b))

    def _tokenize(self, expression):
        tokens = []
        current_number = ""
        for char in expression:
            if char.isdigit() or char == '.':
                current_number += char
            elif char in self.operators or char in "()":
                if current_number:
                    tokens.append(current_number)
                    current_number = ""
                tokens.append(char)
            elif char.isspace():
                if current_number:
                    tokens.append(current_number)
                    current_number = ""
            else:
                raise ValueError(f"Invalid character: {char}")
        if current_number:
            tokens.append(current_number)
        return tokens