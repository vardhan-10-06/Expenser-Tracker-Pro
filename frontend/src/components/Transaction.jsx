import React, {useEffect, useState} from "react";
import { fetchTransactions, deleteTransaction } from "../api.js";
import TransactionTable from "../components/TransactionTable.jsx";

export default function Transactions(){
  const [list, setList] = useState([]);
  useEffect(()=> load(), []);
  async function load(){ setList(await fetchTransactions()); }
  async function onDelete(id){ await deleteTransaction(id); load(); }
  return (
    <div>
      <h2>Transactions</h2>
      <TransactionTable items={list} onDelete={onDelete} />
    </div>
  );
}

