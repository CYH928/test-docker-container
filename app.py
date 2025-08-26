import streamlit as st
import math
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json
import ast
import operator

# Page configuration
st.set_page_config(
    page_title="🧮 World's Best Calculator",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .calculator-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .result-display {
        background: #2c3e50;
        color: #ecf0f1;
        padding: 1.5rem;
        border-radius: 10px;
        font-size: 2rem;
        text-align: right;
        margin-bottom: 1rem;
        font-family: 'Courier New', monospace;
    }
    .history-item {
        background: #34495e;
        color: #ecf0f1;
        padding: 0.5rem;
        margin: 0.2rem 0;
        border-radius: 5px;
        font-family: 'Courier New', monospace;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'calculation_history' not in st.session_state:
    st.session_state.calculation_history = []
if 'current_input' not in st.session_state:
    st.session_state.current_input = ""
if 'result' not in st.session_state:
    st.session_state.result = 0

def add_to_history(expression, result):
    """Add calculation to history"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.calculation_history.append({
        'time': timestamp,
        'expression': expression,
        'result': result
    })
    # Keep only last 20 calculations
    if len(st.session_state.calculation_history) > 20:
        st.session_state.calculation_history.pop(0)

class SafeCalculator:
    """Safe calculator using AST parsing instead of eval()"""
    
    # Supported operators
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.BitXor: operator.xor,
        ast.USub: operator.neg,
    }
    
    # Supported functions
    functions = {
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'log': math.log10,
        'ln': math.log,
        'sqrt': math.sqrt,
        'abs': abs,
        'round': round,
    }
    
    # Constants
    constants = {
        'pi': math.pi,
        'e': math.e,
        'π': math.pi,
    }
    
    def safe_eval(self, expression):
        """Safely evaluate mathematical expressions using AST"""
        try:
            # Preprocess the expression
            expression = self.preprocess(expression)
            
            # Parse the expression into an AST
            node = ast.parse(expression, mode='eval')
            
            # Evaluate the AST
            result = self._eval_node(node.body)
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    def preprocess(self, expression):
        """Preprocess the expression to handle special cases"""
        # Replace constants
        for const, value in self.constants.items():
            expression = expression.replace(const, str(value))
        
        # Replace power operator
        expression = expression.replace('^', '**')
        
        return expression
    
    def _eval_node(self, node):
        """Recursively evaluate AST nodes"""
        if isinstance(node, ast.Constant):  # Numbers
            return node.value
        elif isinstance(node, ast.Num):  # Python < 3.8 compatibility
            return node.n
        elif isinstance(node, ast.BinOp):  # Binary operations
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            return self.operators[type(node.op)](left, right)
        elif isinstance(node, ast.UnaryOp):  # Unary operations
            operand = self._eval_node(node.operand)
            return self.operators[type(node.op)](operand)
        elif isinstance(node, ast.Call):  # Function calls
            func_name = node.func.id
            if func_name in self.functions:
                args = [self._eval_node(arg) for arg in node.args]
                return self.functions[func_name](*args)
            else:
                raise ValueError(f"Unknown function: {func_name}")
        elif isinstance(node, ast.Name):  # Variables/constants
            if node.id in self.constants:
                return self.constants[node.id]
            else:
                raise ValueError(f"Unknown variable: {node.id}")
        else:
            raise TypeError(f"Unsupported node type: {type(node)}")

# Create calculator instance
calculator = SafeCalculator()

def safe_eval(expression):
    """Wrapper for safe evaluation"""
    return calculator.safe_eval(expression)

# Main header
st.markdown('<h1 class="main-header">🧮 World\'s Best Calculator</h1>', unsafe_allow_html=True)

# Sidebar for different calculator modes
st.sidebar.title("🎛️ Calculator Modes")
mode = st.sidebar.selectbox(
    "Choose Calculator Type:",
    ["Basic Calculator", "Scientific Calculator", "Graphing Calculator", "Financial Calculator", "Unit Converter"]
)

if mode == "Basic Calculator":
    st.header("🔢 Basic Calculator")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Display area
        st.markdown('<div class="calculator-container">', unsafe_allow_html=True)
        
        # Input display
        input_display = st.text_input("Enter expression:", value=st.session_state.current_input, key="basic_input")
        
        # Result display
        if st.session_state.result is not None:
            st.markdown(f'<div class="result-display">{st.session_state.result}</div>', unsafe_allow_html=True)
        
        # Calculator buttons
        col_btn1, col_btn2, col_btn3, col_btn4 = st.columns(4)
        
        # Number buttons and operations
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '']
        ]
        
        for row in buttons:
            cols = st.columns(4)
            for i, btn in enumerate(row):
                if btn and cols[i].button(btn, key=f"btn_{btn}_{row}"):
                    if btn == 'C':
                        st.session_state.current_input = ""
                        st.session_state.result = 0
                    elif btn == '=':
                        if st.session_state.current_input:
                            expr = st.session_state.current_input.replace('×', '*').replace('÷', '/')
                            result = safe_eval(expr)
                            st.session_state.result = result
                            add_to_history(st.session_state.current_input, result)
                    elif btn in '0123456789.+-':
                        st.session_state.current_input += btn
                    elif btn == '×':
                        st.session_state.current_input += '*'
                    elif btn == '÷':
                        st.session_state.current_input += '/'
                    elif btn == '±':
                        if st.session_state.current_input:
                            if st.session_state.current_input.startswith('-'):
                                st.session_state.current_input = st.session_state.current_input[1:]
                            else:
                                st.session_state.current_input = '-' + st.session_state.current_input
                    st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.subheader("📜 History")
        for calc in reversed(st.session_state.calculation_history[-10:]):
            st.markdown(f'<div class="history-item">{calc["time"]}<br>{calc["expression"]} = {calc["result"]}</div>', 
                       unsafe_allow_html=True)

elif mode == "Scientific Calculator":
    st.header("🔬 Scientific Calculator")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        expression = st.text_input("Enter mathematical expression:", 
                                 placeholder="e.g., sin(π/2), log(100), sqrt(16)")
        
        col_func1, col_func2, col_func3 = st.columns(3)
        
        with col_func1:
            if st.button("π"):
                expression += "π"
            if st.button("sin"):
                expression += "sin("
            if st.button("cos"):
                expression += "cos("
            
        with col_func2:
            if st.button("e"):
                expression += "e"
            if st.button("tan"):
                expression += "tan("
            if st.button("log"):
                expression += "log("
                
        with col_func3:
            if st.button("√"):
                expression += "sqrt("
            if st.button("ln"):
                expression += "ln("
            if st.button("x²"):
                expression += "^2"
        
        if st.button("Calculate", type="primary"):
            result = safe_eval(expression)
            st.success(f"Result: {result}")
            add_to_history(expression, result)
    
    with col2:
        st.subheader("📐 Common Functions")
        st.info("""
        **Available functions:**
        - sin(x), cos(x), tan(x)
        - log(x) - base 10
        - ln(x) - natural log
        - sqrt(x) - square root
        - π - pi constant
        - e - euler's number
        - ^ - power (e.g., 2^3)
        """)

elif mode == "Graphing Calculator":
    st.header("📊 Graphing Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Function Plotter")
        func_input = st.text_input("Enter function (use x as variable):", 
                                  value="x**2", 
                                  placeholder="e.g., x**2, sin(x), log(x)")
        
        x_min = st.number_input("X minimum:", value=-10.0)
        x_max = st.number_input("X maximum:", value=10.0)
        
        if st.button("Plot Function"):
            try:
                x = np.linspace(x_min, x_max, 1000)
                
                # Safe function evaluation for plotting
                def safe_function_compute(func_str, x_val):
                    """Safely compute function for single x value"""
                    # Replace x with actual value
                    expr = func_str.replace('x', str(x_val))
                    return calculator.safe_eval(expr)
                
                # Vectorized evaluation
                y = []
                for x_val in x:
                    try:
                        result = safe_function_compute(func_input, x_val)
                        if isinstance(result, (int, float)) and not math.isnan(result):
                            y.append(result)
                        else:
                            y.append(None)
                    except:
                        y.append(None)
                
                # Filter out None values for plotting
                valid_indices = [i for i, val in enumerate(y) if val is not None]
                x_plot = [x[i] for i in valid_indices]
                y_plot = [y[i] for i in valid_indices]
                
                if len(x_plot) > 0:
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(x=x_plot, y=y_plot, mode='lines', name=f'f(x) = {func_input}'))
                    fig.update_layout(
                        title=f'Graph of f(x) = {func_input}',
                        xaxis_title='x',
                        yaxis_title='f(x)',
                        template='plotly_dark'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error("Function could not be evaluated in the given range")
                
            except Exception as e:
                st.error(f"Error plotting function: {str(e)}")
    
    with col2:
        st.subheader("📈 Data Visualization")
        
        # Generate sample data
        if st.button("Generate Sample Data"):
            data = {
                'x': np.random.randn(100),
                'y': np.random.randn(100),
                'category': np.random.choice(['A', 'B', 'C'], 100)
            }
            df = pd.DataFrame(data)
            
            # Scatter plot
            fig = px.scatter(df, x='x', y='y', color='category', 
                           title='Sample Data Scatter Plot')
            st.plotly_chart(fig, use_container_width=True)

elif mode == "Financial Calculator":
    st.header("💰 Financial Calculator")
    
    tab1, tab2, tab3 = st.tabs(["Compound Interest", "Loan Calculator", "Investment Analysis"])
    
    with tab1:
        st.subheader("🏦 Compound Interest Calculator")
        
        principal = st.number_input("Principal Amount ($):", min_value=0.01, value=1000.0)
        rate = st.number_input("Annual Interest Rate (%):", min_value=0.01, value=5.0)
        time = st.number_input("Time Period (years):", min_value=0.1, value=10.0)
        compound_freq = st.selectbox("Compounding Frequency:", 
                                   ["Annually", "Semi-annually", "Quarterly", "Monthly", "Daily"])
        
        freq_map = {"Annually": 1, "Semi-annually": 2, "Quarterly": 4, "Monthly": 12, "Daily": 365}
        n = freq_map[compound_freq]
        
        if st.button("Calculate Compound Interest"):
            amount = principal * (1 + (rate/100)/n)**(n*time)
            interest = amount - principal
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Final Amount", f"${amount:,.2f}")
            col2.metric("Interest Earned", f"${interest:,.2f}")
            col3.metric("Growth Factor", f"{amount/principal:.2f}x")
            
            # Growth chart
            years = np.arange(0, time + 1)
            amounts = [principal * (1 + (rate/100)/n)**(n*y) for y in years]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=years, y=amounts, mode='lines+markers', 
                                   name='Investment Growth'))
            fig.update_layout(title='Investment Growth Over Time',
                            xaxis_title='Years',
                            yaxis_title='Amount ($)')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("🏠 Loan Calculator")
        
        loan_amount = st.number_input("Loan Amount ($):", min_value=1.0, value=200000.0)
        interest_rate = st.number_input("Annual Interest Rate (%):", min_value=0.01, value=3.5)
        loan_term = st.number_input("Loan Term (years):", min_value=1, value=30)
        
        if st.button("Calculate Loan Payment"):
            monthly_rate = (interest_rate / 100) / 12
            num_payments = loan_term * 12
            
            if monthly_rate > 0:
                monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate)**num_payments) / \
                                ((1 + monthly_rate)**num_payments - 1)
            else:
                monthly_payment = loan_amount / num_payments
            
            total_payment = monthly_payment * num_payments
            total_interest = total_payment - loan_amount
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Monthly Payment", f"${monthly_payment:,.2f}")
            col2.metric("Total Interest", f"${total_interest:,.2f}")
            col3.metric("Total Payment", f"${total_payment:,.2f}")

elif mode == "Unit Converter":
    st.header("🔄 Unit Converter")
    
    conversion_type = st.selectbox("Conversion Type:", 
                                 ["Length", "Weight", "Temperature", "Volume", "Area"])
    
    if conversion_type == "Length":
        units = {"Meters": 1, "Kilometers": 1000, "Centimeters": 0.01, 
                "Millimeters": 0.001, "Inches": 0.0254, "Feet": 0.3048, 
                "Yards": 0.9144, "Miles": 1609.34}
        
    elif conversion_type == "Weight":
        units = {"Kilograms": 1, "Grams": 0.001, "Pounds": 0.453592, 
                "Ounces": 0.0283495, "Tons": 1000}
        
    elif conversion_type == "Temperature":
        col1, col2 = st.columns(2)
        with col1:
            temp_value = st.number_input("Temperature Value:", value=0.0)
            from_unit = st.selectbox("From:", ["Celsius", "Fahrenheit", "Kelvin"])
        with col2:
            to_unit = st.selectbox("To:", ["Celsius", "Fahrenheit", "Kelvin"])
            
        if st.button("Convert Temperature"):
            # Convert to Celsius first
            if from_unit == "Fahrenheit":
                celsius = (temp_value - 32) * 5/9
            elif from_unit == "Kelvin":
                celsius = temp_value - 273.15
            else:
                celsius = temp_value
            
            # Convert from Celsius to target
            if to_unit == "Fahrenheit":
                result = celsius * 9/5 + 32
            elif to_unit == "Kelvin":
                result = celsius + 273.15
            else:
                result = celsius
                
            st.success(f"{temp_value}° {from_unit} = {result:.2f}° {to_unit}")
    
    else:
        if conversion_type == "Volume":
            units = {"Liters": 1, "Milliliters": 0.001, "Gallons": 3.78541, 
                    "Quarts": 0.946353, "Pints": 0.473176, "Cups": 0.236588}
        elif conversion_type == "Area":
            units = {"Square Meters": 1, "Square Kilometers": 1000000, 
                    "Square Feet": 0.092903, "Square Inches": 0.00064516, "Acres": 4046.86}
        
        col1, col2 = st.columns(2)
        with col1:
            value = st.number_input("Value:", value=1.0)
            from_unit = st.selectbox("From:", list(units.keys()))
        with col2:
            to_unit = st.selectbox("To:", list(units.keys()))
            
        if st.button(f"Convert {conversion_type}"):
            # Convert to base unit then to target unit
            base_value = value * units[from_unit]
            result = base_value / units[to_unit]
            st.success(f"{value} {from_unit} = {result:.6f} {to_unit}")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; margin-top: 2rem;'>
    <h4>🧮 World's Best Calculator</h4>
    <p>Created with ❤️ using Streamlit | Deployed on Google Cloud Run</p>
    <p>Features: Basic, Scientific, Graphing, Financial calculations & Unit conversions</p>
</div>
""", unsafe_allow_html=True)
