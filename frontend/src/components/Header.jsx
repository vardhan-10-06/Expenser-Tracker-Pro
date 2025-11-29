import React from "react";
import { Link, useLocation } from "react-router-dom";


export default function Header(){
  const loc = useLocation();
  return (
    <header className="topbar">
      <div className="brand">ExpensePro</div>
      <nav className="nav">
        <Link className={loc.pathname === "/" ? "active" : ""} to="/">Dashboard</Link>
        <Link className={loc.pathname === "/transactions" ? "active" : ""} to="/transactions">Transactions</Link>
        <Link className={loc.pathname === "/upload" ? "active" : ""} to="/upload">Upload</Link>
      </nav>
    </header>
  );
}
