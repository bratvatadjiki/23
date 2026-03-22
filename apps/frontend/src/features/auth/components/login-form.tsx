"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { login } from "@/shared/api/auth";
import { validateLoginForm } from "../utils";
import { env } from "@/shared/config/env";

export function LoginForm() {
  const router = useRouter();

  const [email, setEmail] = useState("psychologist@test.local");
  const [password, setPassword] = useState("1234");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit() {
    const validationError = validateLoginForm(email, password);
    setError("");

    if (validationError) {
      setError(validationError);
      return;
    }

    try {
      setIsSubmitting(true);

      if (!env.mockAuthEnabled) {
        await login({ email, password });
      }

      router.push("/dashboard");
    } catch {
      setError("Не удалось войти. Проверь логин и пароль.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="login-form-card">
      <div className="login-form-card__header">
        <h1 className="login-form-card__title">Вход в Психотестика</h1>
        <p className="login-form-card__subtitle">
          Кабинет администратора и психолога
        </p>
      </div>

      <div className="login-form-card__fields">
        <div className="login-form-card__field">
          <label className="login-form-card__label">Email</label>
          <Input
            placeholder="Введите email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />
        </div>

        <div className="login-form-card__field">
          <label className="login-form-card__label">Пароль</label>
          <Input
            type="password"
            placeholder="Введите пароль"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>

        {error ? <div className="login-form-card__error">{error}</div> : null}

        <Button onClick={handleSubmit} disabled={isSubmitting}>
          {isSubmitting ? "Входим..." : "Войти"}
        </Button>
      </div>
    </div>
  );
}