import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import axios from 'axios'

function App(){
  const [users,setUsers] = useState([])
  async function getUsers(){
    const response = await axios.get("/api/users")
    setUsers(response.data)
    console.log(users)
  }
  return(
    <>
    <h1>USER IN APP</h1>
    <button onClick={getUsers}>GET USERS</button>
    <div className='maping'>
    {users.map((user) => (
      <div key={user.id} className='container'>
        <p>{user.name}</p>
        <p>{user.email}</p>
      </div>
    ))}
    </div>
    </>
  )
}

export default App
