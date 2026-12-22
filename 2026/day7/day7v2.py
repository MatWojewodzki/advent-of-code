from queue import Queue
from sysconfig import get_config_h_filename


class Vec:
    def __init__(self, x: int | float, y: int | float):
        self.x = x
        self.y = y

    def __neg__(self) -> Vec:
        return Vec(-self.x, -self.y)

    def __add__(self, other: object) -> Vec | NotImplemented:
        if not isinstance(other, Vec):
            return NotImplemented
        return Vec(self.x + other.x, self.y + other.y)

    def __sub__(self, other: object) -> Vec | NotImplemented:
        if not isinstance(other, Vec):
            return NotImplemented
        return Vec(self.x - other.x, self.y - other.y)

    def __mul__(self, other: object) -> Vec | NotImplemented:
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Vec(self.x * other, self.y * other)

    def __truediv__(self, scalar: object) -> Vec | NotImplemented:
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vec(self.x / scalar, self.y / scalar)

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


class Equation:
    def __init__(self):
        self._coefficients: dict[str, int | float] = dict()
        self._right_hand_side = Vec(0, 0)

    def __neg__(self) -> Equation:
        equation = Equation()
        for variable, coefficient in self._coefficients.items():
            equation.set_coefficient(variable, -coefficient)
        equation.set_right_hand_side(-self.get_right_hand_side())
        return equation

    def __isub__(self, other: object) -> Equation | NotImplemented:
        if not isinstance(other, Equation):
            return NotImplemented

        for variable, coefficient in other._coefficients.items():
            self.set_coefficient(variable, self.get_coefficient(variable) - coefficient)
        self.set_right_hand_side(self.get_right_hand_side() - other.get_right_hand_side())
        return self

    def __mul__(self, scalar: object) -> Equation | NotImplemented:
        if not isinstance(scalar, (int, float)):
            return NotImplemented

        equation = Equation()
        for variable, coefficient in self._coefficients.items():
            equation.set_coefficient(variable, coefficient * scalar)
        equation.set_right_hand_side(self.get_right_hand_side() * scalar)
        return equation

    def __itruediv__(self, scalar: object) -> Equation | NotImplemented:
        if not isinstance(scalar, (int , float)):
            return NotImplemented

        equation = Equation()
        for variable, coefficient in self._coefficients.items():
            equation.set_coefficient(variable, coefficient / scalar)
        equation.set_right_hand_side(self.get_right_hand_side() / scalar)
        return equation

    def set_right_hand_side(self, value: Vec):
        self._right_hand_side = value

    def get_right_hand_side(self) -> Vec:
        return self._right_hand_side

    def set_coefficient(self, variable: str, value: int | float):
        self._coefficients[variable] = value

    def get_coefficient(self, variable: str) -> int | float:
        return self._coefficients[variable] if variable in self._coefficients.keys() else 0

    def get_variables(self) -> set[str]:
        return set(self._coefficients.keys())

    def format_with_variables(self, variables: list[str]) -> str:
        result = ""
        for variable in variables:
            result += f"{'+' if self.get_coefficient(variable) >= 0 else '-'} {abs(self.get_coefficient(variable)):4.1f} * {variable}  "
        result += f"= {self.get_right_hand_side()}"
        return result


class EquationSystem:
    def __init__(self):
        self._equations: list[Equation] = []

    def insert(self, equation: Equation):
        self._equations.append(equation)

    def get_variables(self) -> set[str]:
        variables: set[str] = set()
        for equation in self._equations:
            variables = variables.union(equation.get_variables())
        return variables

    def format_with_variables(self, variables: list[str]):
        for equation in self._equations:
            print(equation.format_with_variables(list(variables)))

    def solve_for(self, variable: str) -> Vec | None:
        variables = self.get_variables()
        variables.remove(variable)
        variables = sorted(list(variables))
        variables.append(variable)
        if len(variables) != len(self._equations):
            print(f"number of variables: {len(variables)}")
            print(f"number of equations: {len(self._equations)}")
            return None

        # half-Gaussian elimination
        print("creating traignle")
        # Create a triangle matrix
        for idx, variable in enumerate(variables):
            i = idx
            print(f"finding the first equation with {variable}")
            # Find the first equation with the variable non-zero and move to the top
            non_zero_found = False
            while i < len(self._equations) and not non_zero_found:
                if self._equations[i].get_coefficient(variable) != 0:
                    temp = self._equations[i]
                    self._equations[i] = self._equations[idx]
                    self._equations[idx] = temp
                    non_zero_found = True
                i += 1

            print("after finding")
            self.format_with_variables(variables)

            # cancel the variable in all subsequent equations
            while i < len(self._equations):
                self._equations[i] -= self._equations[idx] * (
                        self._equations[i].get_coefficient(variable) / self._equations[idx].get_coefficient(variable))
                i += 1

            print("after cancellation")
            self.format_with_variables(variables)

        print("created triangle")
        # Create an identity matrix
        # for idx, variable in enumerate(reversed(variables)):
        #     print(f"cancelling above for {variable} with idx {idx}")
        #     for i in range(idx - 1, -1, -1):
        #         self._equations[i] -= self._equations[idx] * self._equations[i].get_coefficient(variable)
        #         print(f"after cancelling with i {i}")
        #         self.format_with_variables(variables)

        # print("after creating identity")
        # self.format_with_variables(variables)

        return self._equations[-1].get_right_hand_side() / self._equations[-1].get_coefficient(variable)


def gather_equations(equations: set[Equation], variable: str) -> EquationSystem:
    system: EquationSystem = EquationSystem()
    equations_added: set[Equation] = set()
    variables_added: set[str] = set()
    variables_to_add = Queue()
    variables_to_add.put(variable)
    while not variables_to_add.empty():
        variable = variables_to_add.get()
        if variable in variables_added:
            continue
        variables_added.add(variable)

        for equation in equations:
            if variable not in equation.get_variables() or equation in equations_added:
                continue
            system.insert(equation)
            equations_added.add(equation)
            for new_variable in equation.get_variables():
                variables_to_add.put(new_variable)

    return system


def main():
    equations: set[Equation] = set()
    with open("input") as f:
        for line in f.readlines():
            line = line.strip()
            point1 = line.split(" ")[0]
            rest = line.removeprefix(point1 + " is ")

            equation = Equation()
            if rest.startswith("at"):
                coords = tuple(map(int, rest.removeprefix("at ").split(',')))
                equation.set_coefficient(point1, 1)
                equation.set_right_hand_side(Vec(coords[0], coords[1]))

            elif rest.startswith("between"):
                equation = Equation()
                point2, point3 = rest.removeprefix("between ").split(" and ")
                equation.set_coefficient(point1, 2)
                equation.set_coefficient(point2, -1)
                equation.set_coefficient(point3, -1)

            else:  # from
                delta, point0 = rest.split(" from ")
                dx, dy = map(int, delta.split(','))
                equation.set_coefficient(point1, 1)
                equation.set_coefficient(point0, -1)
                equation.set_right_hand_side(Vec(dx, dy))

            equations.add(equation)

    eq_system_shovel = gather_equations(equations, "SHOVEL")
    for eq in eq_system_shovel._equations:
        print(eq)
    print()
    print(eq_system_shovel)
    shovel_coords = eq_system_shovel.solve_for("SHOVEL")
    print(f"{int(shovel_coords.x)},{int(shovel_coords.y)}")

    eq_system_x = gather_equations(equations, "X")
    eq_system_x.format_with_variables(['X'])
    x_coords = eq_system_x.solve_for("X")
    print(f"{int(x_coords.x)},{int(x_coords.y)}")


if __name__ == "__main__":
    main()