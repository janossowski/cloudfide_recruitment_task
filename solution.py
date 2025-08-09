import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if not re.match(r'^[A-Za-z_]+$', new_column):
        return pd.DataFrame([])
    
    if not re.match(r'^[A-Za-z_0-9\s\+\-\*]+$', role):
        return pd.DataFrame([])
    
    role = role.replace(" ", "")
    
    operators = ["+", "-", "*"]
    for op in operators:
        if op in role:
            lhs, rhs = role.split(op)
            lhs = lhs.strip()
            rhs = rhs.strip()
            
            if lhs not in df.columns or rhs not in df.columns:
                return pd.DataFrame([])
            
            if op == "+":
                df[new_column] = df[lhs] + df[rhs]
            elif op == "-":
                df[new_column] = df[lhs] - df[rhs]
            elif op == "*":
                df[new_column] = df[lhs] * df[rhs]
            
            return df
    
    return pd.DataFrame([])
