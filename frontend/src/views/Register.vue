<template>
  <div class="register-page">
    <div class="register-card">
      <div class="register-header">
        <h1>创建账号</h1>
        <p>注册豆瓣电影分析系统</p>
      </div>
      <div class="register-form">
        <div class="form-group">
          <label>用户名</label>
          <input v-model="form.username" placeholder="请输入用户名" />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input v-model="form.password" type="password" show-password placeholder="请输入密码" />
        </div>
        <div class="register-actions">
          <button class="btn" @click="submit">注册</button>
          <button class="btn btn-secondary" @click="$router.push('/login')">返回登录</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { register as registerApi } from '../api/auth'

const form = reactive({ username: '', password: '' })

const submit = async () => {
  const res = await registerApi(form)
  alert(res.data.msg)
}
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.register-card {
  background: linear-gradient(145deg,#1a1f2e,#131826);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 18px;
  padding: 40px;
  width: 100%;
  max-width: 420px;
  box-shadow: 0 8px 40px rgba(0,0,0,0.5);
  position: relative;
  overflow: hidden;
}
.register-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2px;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
}
.register-header {
  text-align: center;
  margin-bottom: 32px;
}
.register-header h1 {
  font-size: 24px;
  font-weight: 800;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 8px;
}
.register-header p {
  color: #9ca3af;
  font-size: 14px;
}
.form-group {
  margin-bottom: 20px;
}
.form-group label {
  display: block;
  margin-bottom: 8px;
  color: #9ca3af;
  font-weight: 500;
  font-size: 14px;
}
.form-group input {
  width: 100%;
  padding: 12px 16px;
  background: #1e2438;
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 10px;
  font-size: 14px;
  color: #f1f3f5;
  font-family: inherit;
  transition: border-color 0.2s ease;
  outline: none;
}
.form-group input:focus {
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.15);
}
.form-group input::placeholder { color: #6b7280; }
.register-actions {
  display: flex;
  gap: 12px;
  margin-top: 28px;
}
.btn {
  flex: 1;
  background: linear-gradient(135deg,#6366f1,#8b5cf6,#a855f7);
  color: white;
  border: none;
  padding: 12px;
  border-radius: 10px;
  cursor: pointer;
  font-size: 15px;
  font-weight: 600;
  transition: all 0.2s ease;
  font-family: inherit;
  box-shadow: 0 4px 14px rgba(99,102,241,0.25);
}
.btn:hover { transform: translateY(-1px); box-shadow: 0 6px 20px rgba(99,102,241,0.35); }
.btn-secondary {
  background: #1e2438;
  color: #9ca3af;
  box-shadow: none;
  border: 1px solid rgba(255,255,255,0.06);
}
.btn-secondary:hover { background: #1f2537; color: #f1f3f5; box-shadow: none; }
</style>
