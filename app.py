"""
===================================================================
Application: Enterprise AI Financial Mathematics Platform
Author: Oluoch Stephen
Year: 2026
Description: Production-ready quantitative engine for nominal and 
             continuous interest calculus with agentic AI schemas.
===================================================================
"""

import os
import math
from flask import Flask, render_template, request, jsonify

# AUTHOR META INFORMATION
__author__ = "Oluoch Stephen"
__copyright__ = "Copyright 2026, Oluoch Stephen"
__version__ = "1.0.0"

class AdvancedFinancialEngine:
    @staticmethod
    def future_value_nominal(pv: float, nominal_rate: float, m: int, years: float) -> float:
        """Calculates Future Value using a nominal rate compounded m times per year."""
        rate_per_period = (nominal_rate / 100) / m
        total_periods = m * years
        return round(pv * ((1 + rate_per_period) ** total_periods), 2)

    @staticmethod
    def future_value_continuous(pv: float, force_of_interest: float, years: float) -> float:
        """Calculates Future Value under a constant continuous force of interest (delta)."""
        delta = force_of_interest / 100
        return round(pv * math.exp(delta * years), 2)


class FinancialGuardrail:
    @staticmethod
    def verify(pv: float, rate: float, years: float, result_fv: float, calc_type: str) -> tuple[bool, str]:
        """Audits calculations against quantitative finance boundary envelopes."""
        if result_fv < pv:
            return False, f"Anomalous Accumulation: Future Value (${result_fv}) dropped below principal (${pv})."
        
        # Continuous compounding represents the absolute upper compounding bound for safety validation
        max_bound = pv * math.exp((rate / 100) * years)
        if calc_type == 'nominal' and result_fv > (max_bound + 1e-2):
            return False, f"Envelope Breach: Result (${result_fv}) exceeds theoretical maximum continuous bound (${round(max_bound, 2)})."
        
        return True, "Passed deterministic quantitative verification checks."


# Initialize Flask App
app = Flask(__name__, template_folder='templates')

@app.route('/', methods=['GET'])
def home():
    """Renders the user dashboard interface."""
    return render_template('index.html', result=None, error=None)

@app.route('/api/v1/compute', methods=['POST'])
def secure_compute():
    """
    Unified Endpoint: Seamlessly processes both standard HTML 
    form submissions and programmatic JSON requests from AI Agents.
    """
    is_json = request.is_json
    data = request.get_json() if is_json else request.form
    
    try:
        calc_type = data.get('calc_type')
        pv = float(data.get('pv'))
        years = float(data.get('years'))
        rate = float(data.get('rate'))
        
        # Route to correct financial math framework
        if calc_type == 'nominal':
            m = int(data.get('m', 12))
            res = AdvancedFinancialEngine.future_value_nominal(pv, rate, m, years)
        elif calc_type == 'continuous':
            res = AdvancedFinancialEngine.future_value_continuous(pv, rate, years)
        else:
            raise ValueError("Unsupported execution matrix context.")
            
        # Run calculation through safety guardrail audit
        passed, msg = FinancialGuardrail.verify(pv, rate, years, res, calc_type)
        if not passed:
            raise ValueError(f"Guardrail Exception: {msg}")
            
        # Return structured JSON for API/Agents, or render to the web UI
        if is_json:
            return jsonify({
                "status": "SUCCESS", 
                "developer": __author__,
                "future_value": res, 
                "audit": msg
            })
        return render_template('index.html', result=res, audit_msg=msg, error=None)
        
    except Exception as e:
        if is_json:
            return jsonify({"status": "GUARDRAIL_VIOL
