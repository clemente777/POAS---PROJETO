import '../Login/Login.css'
import '../Login/RecuperarSenha.css'

import { useState } from 'react'
import axios from 'axios'
import { API_URL } from '../../services/api'
import tratarErro from '../../services/tratarErro'

import logo from '../../assets/logo.png'
import Input from '../../components/Input/Input'
import Button from '../../components/button/Button'

function EsqueciSenha() {
  const [email, setEmail] = useState('')
  const [erro, setErro] = useState('')
  const [sucesso, setSucesso] = useState('')
  const [carregando, setCarregando] = useState(false)

  async function enviar(e) {
    e.preventDefault()

    // Evita envios duplicados enquanto a requisição está em andamento.
    if (carregando) return

    setErro('')
    setSucesso('')
    setCarregando(true)

    try {
      const resposta = await axios.post(`${API_URL}/senha/esqueci`, {
        email: email.trim(),
      })

      setSucesso(
        resposta.data?.mensagem ||
          'Se o e-mail estiver cadastrado, enviaremos um link para redefinir a senha.'
      )
    } catch (error) {
      console.error('Erro esqueci senha:', error.response)

      setErro(tratarErro(error).mensagem)
    } finally {
      setCarregando(false)
    }
  }

  return (
    <div className="login">
      <div className="left">
        <img src={logo} alt="Logo" />
      </div>

      <div className="right">
        <div className="box">
          <h1 className="titulo-recuperar">Esqueceu a senha?</h1>

          {sucesso ? (
            <>
              <p className="sucesso-recuperar">{sucesso}</p>

              <p className="texto-recuperar">
                Confira também a caixa de spam. O link vale por 30 minutos.
              </p>
            </>
          ) : (
            <>
              <p className="texto-recuperar">
                Informe o e-mail da sua conta e enviaremos um link para você criar uma
                nova senha.
              </p>

              <form onSubmit={enviar}>
                {erro && <p className="erro-login erro-recuperar">{erro}</p>}

                <Input
                  type="email"
                  placeholder="Email"
                  autoComplete="email"
                  inputMode="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                />

                <Button>{carregando ? 'Enviando...' : 'Enviar link'}</Button>
              </form>
            </>
          )}

          <div className="links">
            <a href="/login">Voltar para o login</a>
          </div>
        </div>
      </div>
    </div>
  )
}

export default EsqueciSenha
