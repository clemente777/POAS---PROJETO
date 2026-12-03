function tratarErro(error) {
  // ====================================
  // ERRO VINDO DO FASTAPI
  // ====================================

  if (error.response) {
    const status = error.response.status

    const detalhe = error.response.data?.detail

    // Erro simples do HTTPException

    if (typeof detalhe === 'string') {
      return {
        titulo: 'Erro na operação',

        mensagem: detalhe,

        status: status,
      }
    }

    // Erro de validação Pydantic

    if (Array.isArray(detalhe)) {
      const mensagens = detalhe.map((item) => {
        // Formato do projeto: { campo, mensagem }. Formato padrão: { loc, msg }.
        const campo = item.campo ?? (item.loc ? item.loc[item.loc.length - 1] : 'campo')

        const texto = item.mensagem ?? item.msg

        return `${campo}: ${texto}`
      })

      return {
        titulo: 'Dados inválidos',

        mensagem: mensagens.join('\n'),

        status: status,
      }
    }

    return {
      titulo: 'Erro no servidor',

      mensagem: 'O servidor retornou um erro.',

      status: status,
    }
  }

  // ====================================
  // SERVIDOR NÃO RESPONDEU
  // ====================================

  if (error.request) {
    return {
      titulo: 'Servidor offline',

      mensagem: 'Não foi possível conectar com a API.',

      status: null,
    }
  }

  // ====================================
  // ERRO DESCONHECIDO
  // ====================================

  return {
    titulo: 'Erro inesperado',

    mensagem: error.message,

    status: null,
  }
}

export default tratarErro
