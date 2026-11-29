// Creates the Portuguese quote-request Google Form for Happy Events Photo Booth Lisboa.
// Run createForm() once from script.google.com while signed in as bookings.happyevents@gmail.com.
function createForm() {
  var form = FormApp.create('Pedido de Orçamento – Happy Events Photo Booth Lisboa');
  form.setDescription(
    'Obrigado pelo vosso interesse! Preencham este formulário com os detalhes do evento e ' +
    'enviamos a disponibilidade e um orçamento completo, com a deslocação incluída, normalmente no mesmo dia.\n\n' +
    'Servimos Lisboa e arredores: Parque das Nações, Oeiras, Sintra, Cascais, Estoril, Almada, Loures, Amadora e Setúbal.');
  form.setConfirmationMessage(
    'Obrigado! Recebemos o vosso pedido. Vamos responder por email ou WhatsApp com a disponibilidade e o orçamento, normalmente no mesmo dia.');
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setProgressBar(true);

  // Secção 1 – Contacto
  form.addSectionHeaderItem().setTitle('Os vossos dados');
  form.addTextItem().setTitle('Nome completo').setRequired(true);
  form.addTextItem().setTitle('Email').setRequired(true)
    .setValidation(FormApp.createTextValidation().requireTextIsEmail()
      .setHelpText('Indiquem um email válido.').build());
  form.addTextItem().setTitle('Telemóvel / WhatsApp')
    .setHelpText('Com o indicativo, por exemplo +351 912 345 678').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Como preferem ser contactados?')
    .setChoiceValues(['Email', 'WhatsApp', 'Chamada telefónica']).setRequired(true);

  // Secção 2 – Evento
  form.addPageBreakItem().setTitle('O vosso evento');
  form.addMultipleChoiceItem().setTitle('Tipo de evento')
    .setChoiceValues(['Casamento', 'Evento corporativo / festa de empresa', 'Ativação de marca / feira',
      'Aniversário', 'Batizado / comunhão', 'Festa de Natal ou fim de ano', 'Festa de finalistas / escola'])
    .showOtherOption(true).setRequired(true);
  form.addDateItem().setTitle('Data do evento').setRequired(true);
  form.addTimeItem().setTitle('Hora de início prevista do photo booth');
  form.addTextItem().setTitle('Nome do espaço / local do evento')
    .setHelpText('Por exemplo: nome da quinta, hotel ou morada').setRequired(true);
  form.addListItem().setTitle('Concelho / zona')
    .setChoiceValues(['Lisboa', 'Parque das Nações', 'Oeiras', 'Sintra', 'Cascais', 'Estoril',
      'Almada', 'Loures', 'Amadora', 'Setúbal', 'Outro concelho']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Número de convidados')
    .setChoiceValues(['Menos de 50', '50 a 100', '100 a 150', '150 a 250', 'Mais de 250']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('O evento é')
    .setChoiceValues(['Interior', 'Exterior (coberto)', 'Exterior (sem cobertura)', 'Ainda não sei']);

  // Secção 3 – Cabine
  form.addPageBreakItem().setTitle('Cabine e extras');
  form.addCheckboxItem().setTitle('Que cabine(s) vos interessa(m)?')
    .setChoiceValues(['Photo Booth com Impressões', 'Plataforma 360º', 'Glam Booth (preto e branco)',
      'Photo Booth Itinerante', 'Cabine Fechada LED', 'Selfie Booth Digital', 'Ainda não sei – preciso de ajuda'])
    .setRequired(true);
  form.addMultipleChoiceItem().setTitle('Quantas horas de photo booth?')
    .setChoiceValues(['2 horas', '3 horas', '4 horas', '5 horas ou mais', 'Ainda não sei']).setRequired(true);
  form.addCheckboxItem().setTitle('Extras que vos interessam')
    .setChoiceValues(['Impressões instantâneas ilimitadas', 'Parede de sebe verde', 'Néon personalizado',
      'Livro de convidados com scrapbook', 'Audio guest book (mensagens de voz)', 'Adereços temáticos premium',
      'Passadeira vermelha e baias']);
  form.addTextItem().setTitle('Orçamento aproximado (opcional)').setHelpText('Por exemplo: 400–600 €');
  form.addMultipleChoiceItem().setTitle('Como nos conheceram?')
    .setChoiceValues(['Google', 'Instagram', 'Casamentos.pt', 'Recomendação de amigos', 'Espaço / organizador do evento'])
    .showOtherOption(true);
  form.addParagraphTextItem().setTitle('Mais detalhes sobre o evento')
    .setHelpText('Tema, cores, nomes para o template, logótipo, pedidos especiais…');
  form.addMultipleChoiceItem().setTitle('Autorizam que usemos os vossos dados apenas para responder a este pedido?')
    .setChoiceValues(['Sim, autorizo']).setRequired(true);

  Logger.log('EDIT: ' + form.getEditUrl());
  Logger.log('PUBLIC: ' + form.getPublishedUrl());
  Logger.log('SHORT: ' + form.shortenFormUrl(form.getPublishedUrl()));
}
