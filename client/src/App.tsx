import { useState } from 'react'
import './App.css'

function App() {
  const [message, setMessage] = useState('Нажми кнопку, чтобы получить ответ от backend')

  const getMessage = async () => {
    try {
      const response = await fetch('/api/hello')
      const data = await response.json()
      setMessage(data.message)
    } catch (error) {
      setMessage('Ошибка при запросе к backend')
      console.error(error)
    }
  }

  return (
    <div className="app">
      <h1>React + Python</h1>
      <button onClick={getMessage}>Получить сообщение</button>
      <p>{message}</p>
    </div>
  )
}

export default App