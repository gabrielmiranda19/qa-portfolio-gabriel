import http from 'k6/http';
import { check, sleep } from 'k6';

const URL = __ENV.SERVEREST_URL || 'http://localhost:3000';

export const options = {
  // Sobe até 20 usuários simultâneos, mantém e desce.
  stages: [
    { duration: '10s', target: 20 },
    { duration: '30s', target: 20 },
    { duration: '5s', target: 0 },
  ],
  // Se um limite estourar, o k6 termina com erro e o CI fica vermelho.
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],
    checks: ['rate>0.99'],
  },
};

export default function () {
  const lista = http.get(`${URL}/produtos`);
  check(lista, {
    'lista responde 200': (r) => r.status === 200,
    'lista traz produtos': (r) => r.status === 200 && r.json('quantidade') > 0,
  });
  if (lista.status !== 200) return;

  const id = lista.json('produtos.0._id');
  const produto = http.get(`${URL}/produtos/${id}`, { tags: { name: 'produto por id' } });
  check(produto, { 'produto responde 200': (r) => r.status === 200 });

  sleep(1);
}
