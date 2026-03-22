export function validateLoginForm(email: string, password: string) {
  if (!email.trim() || !password.trim()) {
    return "Заполни email и пароль";
  }

  const emailRegex = /\S+@\S+\.\S+/;

  if (!emailRegex.test(email)) {
    return "Введите корректный email";
  }

  if (password.length < 4) {
    return "Пароль должен быть не короче 4 символов";
  }

  return "";
}