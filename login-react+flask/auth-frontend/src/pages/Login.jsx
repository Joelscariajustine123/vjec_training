import { useState } from "react";
import API from "../api";
import { useNavigate, Link } from "react-router-dom";
import "../styles/Home.css";

function Login() {
  const [form,setForm]=useState({name:"",password:""});
  const navigate=useNavigate();

  const handleChange=e=>{
    setForm({...form,[e.target.name]:e.target.value});
  };

  const handleSubmit=async e=>{
    e.preventDefault();
    try{
      await API.post("/login",form);
      navigate("/home");
    }catch{
      alert("Invalid Login");
    }
  };

  return (
    <div className="login-container">
      <h2>Login</h2>
      <form onSubmit={handleSubmit} className="login-form">
        <input name="name" placeholder="Username" onChange={handleChange}/>
        <input name="password" type="password" placeholder="Password" onChange={handleChange}/>
        <button>Login</button>
      </form>

      <p>No account? <Link to="/register">Register</Link></p>
    </div>
  );
}

export default Login;