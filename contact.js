// Duolab contact: WhatsApp remains the current commercial channel. Email links are in index.html.
const contactNumber='5511985063648';
const brief=document.getElementById('brief');
brief.addEventListener('submit',event=>{event.preventDefault();const data=new FormData(brief);const message='Olá! Gostaria de solicitar um orçamento com a Duolab.\n\nNome: '+String(data.get('client')).trim()+'\nTipo de projeto: '+data.get('kind')+'\nIdeia: '+String(data.get('idea')).trim();window.duolabTrack?.('quote_request');window.location.href='https://wa.me/'+contactNumber+'?text='+encodeURIComponent(message);});
