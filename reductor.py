import sympy as sp
import numpy as np

class ModelFreezer:
    def __init__(self, equation_strings):
        self.parsed_eqs = [parse_equation(eq) for eq in equation_strings]
        self.frozen_values = {}  
        
    def freeze_state(self, variable_name, constant_value):
        var_symbol = sp.Symbol(variable_name)
        self.frozen_values[var_symbol] = constant_value
        print(f"[FREEZER] State '{variable_name}' locked to constant: {constant_value}")
        
    def compile_reduced_model(self):
        active_equations = []
        
        for eq in self.parsed_eqs:
            target = eq["target"]
            
            if target in self.frozen_values:
                continue
                
            reduced_expr = eq["expression"].subs(self.frozen_values)
            
            active_equations.append({
                "target": target,
                "reduced_expression": reduced_expr,
                "dependencies": list(reduced_expr.free_symbols)
            })
            
        return active_equations

def parse_equation(eq_str): # not for diff alg please. otherwise stuff will break
    lhs_str, rhs_str = eq_str.split("=")
    
    target_var = sp.Symbol(lhs_str.strip())
    expr = sp.sympify(rhs_str.strip())
    dependencies = list(expr.free_symbols)
    
    return {
        "target": target_var,
        "expression": expr,
        "variables": dependencies
    }

def parse_algdiff (eq_str):
    lhs_str, rhs_str = eq_str.split("=")

    target_var = sp.Symbol(lhs_str.strip())
    expr = sp.sympify(rhs_str.strip())

    dependencies = sorted(list(expr.free_symbols), key=str)
    compiled_func = sp.lambdify(dependencies, expr, 'numpy')

    return {
        "target": target_var,
        "expression": expr,
        "arguments": dependencies,
        "function": compiled_func
    }

def parse_algdiff_symbol (eq_str, state_var_name, indep_var_name="t"):
    lhs_str, rhs_str = eq_str.split("=")

    t = sp.Symbol(indep_var_name)
    state_func = sp.Function(state_var_name)(t)

    raw_rhs = sp.sympify(rhs_str.strip())
    flat_state_symbol = sp.Symbol(state_var_name)

    dynamic_rhs = raw_rhs.subs(flat_state_symbol, state_func)
    ode = sp.Eq(state_func.diff(t), dynamic_rhs)
    symbolic_solution = sp.dsolve(ode, state_func)
    
    return {
        "formatted_ode": ode,
        "symbolic_solution": symbolic_solution,
        "rhs_expression": symbolic_solution.rhs,
        "json_safe_solution": str(symbolic_solution)
    }