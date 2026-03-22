"use client";

import { useState } from "react";

export default function LoginPage() {
  const [email, setEmail] = useState("psy1@example.com");
  const [password, setPassword] = useState("12345678");
  const [result, setResult] = useState("");

  const handleLogin = async () => {
    try {
      const res = await fetch("http://localhost:8000/api/v1/auth/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          email,
          password,
        }),
      });

      if (!res.ok) {
        throw new Error("Ошибка логина");
      }

      const data = await res.json();

      // 🔥 сохраняем токен
      localStorage.setItem("token", data.access_token);

      setResult("Логин успешный ✅");
    } catch (e) {
      setResult("Ошибка логина ❌");
    }
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>Login</h1>

      <input
        placeholder="Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />
      <br /><br />

      <input
        type="password"
        placeholder="Пароль"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />
      <br /><br />

      <button onClick={handleLogin}>
        Войти
      </button>

      <pre>{result}</pre>
    </div>
  );
}