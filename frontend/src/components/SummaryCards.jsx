import React from "react";
import "./SummaryCards.css";

export default function SummaryCards({ income, expense, balance }) {
  return (
    <div className="summary-container">
      <div className="summary-card income">
        <h3>Total Income</h3>
        <p>₹ {income}</p>
      </div>

      <div className="summary-card expense">
        <h3>Total Expense</h3>
        <p>₹ {expense}</p>
      </div>

      <div className="summary-card balance">
        <h3>Balance</h3>
        <p>₹ {balance}</p>
      </div>
    </div>
  );
}
