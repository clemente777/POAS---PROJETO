import '../Login/Login.css'
import '../Login/RecuperarSenha.css'

import { useEffect, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import axios from 'axios'
import { API_URL } from '../../services/api'
import tratarErro from '../../services/tratarErro'

import logo from '../../assets/logo.png'
import Input from '../../components/Input/Input'
import Button from '../../components/button/Button'

const SENHA_MINIMA = 6

const MENSAGEM_LINK_INVALIDO =
  'Link inválido ou expirado. Solicite uma nova redefinição de senha.'

function RedefinirSenha() {
  const navigate = useNavigate()

  const [searchParams] = useSearchParams()
  const token = searchParams.get('token') || ''

  // verificando | valido | invalido | concluido
  const [status, setStatus] = useState(token ? 'verificando' : 'invalido')
  const [mensagemInvalido, setMensagemInvalido] = useState(MENSAGEM_LINK_INVALIDO)

  const [novaSenha, setNovaSenha] = useState('')
  const [confirmarSenha, setConfirmarSenha] = useState('')

  const [erro, setErro] = useState('')
  const [carregando, setCarregando] = useState(false)

  // Confere se o link ainda é válido assim que a tela abre.
  useEffect(() => {
    if (!token) return

    let cancelado = false

    axios
      .post(`${API_URL}/senha/validar-token`, { token })
      .then(() => {
        if (!cancelado) setStatus('valido')
      })
      .catch((error) => {
        if (cancelado) return

        setMensagemInvalido(tratarErro(error).mensagem)
        setStatus('invalido')
      })

    return () => {
      cancelado = true
    }
  }, [token])

  // Após redefinir, volta para o login depois de alguns segundos.
  useEffect(() => {
    if (status !== 'concluido') return

    const temporizador = setTimeout(() => navigate('/login'), 3000)

    return () => clearTimeout(temporizador)
  }, [status, navigate])

  async function redefinir(e) {
    e.preventDefault()

    if (carregando) return

    setErro('')

    if (novaSenha.length < SENHA_MINIMA) {
      setErro(`A senha deve possuir no mínimo ${SENHA_MINIMA} caracteres.`)
      return
    }

    if (novaSenha !== confirmarSenha) {
      setErro('As senhas não conferem.')
      return
    }

    setCarregando(true)

    try {
      await axios.post(`${API_URL}/senha/redefinir`, {
        token,
        nova_senha: novaSenha,
      })

      setStatus('concluido')
    } catch (error) {
      console.error('Erro redefinir senha:', error.response)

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
          <h1 className="titulo-recuperar">Nova senha</h1>

          {status === 'verificando' && (
            <p className="texto-recuperar">Verificando o link...</p>
          )}

          {status === 'invalido' && (
            <>
              <p className="erro-login erro-recuperar">{mensagemInvalido}</p>

              <div className="links">
                <a href="/esqueci-senha">Solicitar novo link</a>
                <a href="/login">Voltar para o login</a>
              </div>
            </>
          )}

          {status === 'valido' && (
            <>
              <p className="texto-recuperar">
                Escolha uma nova senha com no mínimo {SENHA_MINIMA} caracteres.
              </p>

              <form onSubmit={redefinir}>
                {erro && <p className="erro-login erro-recuperar">{erro}</p>}

                <Input
                  type="password"
                  placeholder="Nova senha"
                  autoComplete="new-password"
                  required
                  value={novaSenha}
                  onChange={(e) => setNovaSenha(e.target.value)}
                />

                <Input
                  type="password"
                  placeholder="Confirmar nova senha"
                  autoComplete="new-password"
                  required
                  value={confirmarSenha}
                  onChange={(e) => setConfirmarSenha(e.target.value)}
                />

                <Button>{carregando ? 'Salvando...' : 'Redefinir senha'}</Button>
              </form>

              <div className="links">
                <a href="/login">Voltar para o login</a>
              </div>
            </>
          )}

          {status === 'concluido' && (
            <>
              <p className="sucesso-recuperar">
                Senha redefinida com sucesso! Você será redirecionado para o login.
              </p>

              <div className="links">
                <a href="/login">Ir para o login agora</a>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  )
}

export default RedefinirSenha
