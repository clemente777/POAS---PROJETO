import './Dashboard.css'

import { useCallback, useEffect, useState } from 'react'
import { RefreshCw } from 'lucide-react'

import api from '../../services/api'
import Sidebar from '../../components/Sidebar/Sidebar'

import { useAuth } from '../../contexts/AuthContext'

import AdminDashboard from './AdminDashboard'
import VeterinarioDashboard from './VeterinarioDashboard'
import ClienteDashboard from './ClienteDashboard'

const ENDPOINT_POR_PERFIL = {
  Administrador: '/dashboard/admin',
  Veterinário: '/dashboard/veterinario',
  Cliente: '/dashboard/cliente',
}

function Dashboard() {
  const { usuario } = useAuth()

  const [sidebarAberto, setSidebarAberto] = useState(true)
  const [dados, setDados] = useState({})
  const [carregando, setCarregando] = useState(true)
  const [erro, setErro] = useState('')

  const carregarDashboard = useCallback(async () => {
    const endpoint = ENDPOINT_POR_PERFIL[usuario?.perfil]

    if (!endpoint) {
      await Promise.resolve()
      setDados({})
      setCarregando(false)
      return
    }

    try {
      const resposta = await api.get(endpoint)
      setDados(resposta.data)
      setErro('')
    } catch (error) {
      console.error(error)
      setErro('Erro ao carregar o Dashboard.')
    } finally {
      setCarregando(false)
    }
  }, [usuario?.perfil])

  useEffect(() => {
    let ignorar = false

    async function buscarDashboard() {
      const endpoint = ENDPOINT_POR_PERFIL[usuario?.perfil]

      if (!endpoint) {
        await Promise.resolve()
        if (!ignorar) {
          setDados({})
          setCarregando(false)
        }
        return
      }

      try {
        const resposta = await api.get(endpoint)
        if (!ignorar) {
          setDados(resposta.data)
          setErro('')
        }
      } catch (error) {
        if (!ignorar) {
          console.error(error)
          setErro('Erro ao carregar o Dashboard.')
        }
      } finally {
        if (!ignorar) setCarregando(false)
      }
    }

    if (usuario) buscarDashboard()

    return () => {
      ignorar = true
    }
  }, [usuario])

  if (carregando) {
    return <div className="loading-dashboard">Carregando dashboard...</div>
  }

  const ehCliente = usuario?.perfil === 'Cliente'
  const primeiroNome = (usuario?.nome || usuario?.name || '').trim().split(' ')[0]

  return (
    <div className="dashboard">
      <Sidebar perfil={usuario?.perfil} setSidebarAberto={setSidebarAberto} />

      <main className={`dashboard-content ${sidebarAberto ? 'aberto' : 'fechado'}`}>
        <header className="dashboard-header">
          <div className="dashboard-title">
            {ehCliente ? (
              <>
                <h1>Olá{primeiroNome ? `, ${primeiroNome}` : ''}!</h1>
                <p>O que você precisa para o seu pet hoje?</p>
              </>
            ) : (
              <>
                <h1>Dashboard {usuario?.perfil}</h1>
                <p>Bem-vindo ao sistema Petonline24h</p>
              </>
            )}
          </div>

          <button
            className="btn-refresh"
            aria-label="Atualizar dashboard"
            onClick={() => {
              setCarregando(true)
              carregarDashboard()
            }}
          >
            <RefreshCw size={16} />
            <span className="btn-refresh-texto">Atualizar</span>
          </button>
        </header>

        {erro && <p className="dashboard-erro">{erro}</p>}

        {usuario?.perfil === 'Administrador' && <AdminDashboard dados={dados} />}
        {usuario?.perfil === 'Veterinário' && <VeterinarioDashboard dados={dados} />}
        {usuario?.perfil === 'Cliente' && <ClienteDashboard dados={dados} />}
      </main>
    </div>
  )
}

export default Dashboard
