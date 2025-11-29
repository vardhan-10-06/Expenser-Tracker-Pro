import React from "react";

export default function TransactionTable({items, onDelete}) {
  return (
    <table className="tx-table">
      <thead>
        <tr><th>Title</th><th>Amount</th><th>Type</th><th>Category</th><th>Action</th></tr>
      </thead>
      <tbody>
        {items.map(it => (
          <tr key={it.id}>
            <td>{it.title}</td>
            <td>₹ {it.amount}</td>
            <td>{it.type}</td>
            <td>{it.category}</td>
            <td><button onClick={()=>onDelete(it.id)} className="del-btn">Delete</button></td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
