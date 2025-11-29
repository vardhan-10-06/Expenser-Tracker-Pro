import React, { useEffect, useState } from "react";
import { fetchTransactions, addTransaction } from "../api";
import SummaryCards from "../components/SummaryCards.jsx";
import TransactionTable from "./TransactionTable.jsx";

export default function Dashboard(){
  const [list, setList] = useState([]);
  const [form, setForm] = useState({title:"", amount:"", type:"income", category:""});

 useEffect(() => {
  async function load() {
    const data = await fetchTransactions();
    setTransactions(data);
  }
  load();
}, []);


  function totals(arr){
    let income=0, expense=0;
    arr.forEach(t => {
      if (t.type === "income") income += t.amount;
      else expense += t.amount;
    });
    return {income, expense};
  }

  async function handleAdd(e){
    e.preventDefault();
    await addTransaction({
      title: form.title,
      amount: parseFloat(form.amount),
      type: form.type,
      category: form.category
    });
    setForm({title:"", amount:"", type:"income", category:""});
    load();
  }

  const { income, expense } = totals(list);

  return (
    <div>
      <h2>Dashboard</h2>
      <SummaryCards income={income} expense={expense} />

      <div className="two-col">
        <form onSubmit={handleAdd} className="add-form">
          <input placeholder="Title" value={form.title} onChange={e=>setForm({...form, title:e.target.value})} />
          <input placeholder="Amount" value={form.amount} onChange={e=>setForm({...form, amount:e.target.value})} />
          <select value={form.type} onChange={e=>setForm({...form, type:e.target.value})}>
            <option value="income">Income</option>
            <option value="expense">Expense</option>
          </select>
          <input placeholder="Category" value={form.category} onChange={e=>setForm({...form, category:e.target.value})} />
          <button type="submit">Add</button>
        </form>

        <div className="recent">
          <h3>Recent Transactions</h3>
          <TransactionTable items={list.slice(-6).reverse()} onDelete={async (id)=>{ await fetch(`/transactions/${id}`, {method:"DELETE"}); load(); }} />
        </div>
      </div>
    </div>
  );
}
