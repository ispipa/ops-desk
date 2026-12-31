import http from 'k6/http';
import { check, sleep } from 'k6';
import { Counter } from 'k6/metrics';

const BASE_URL = __ENV.BASE_URL || 'http://localhost:8000';
const DURATION = __ENV.DURATION || '30s';
const VUS = parseInt(__ENV.VUS) || 10;

export const errorCount = new Counter('errors');

export const options = {
  vus: VUS,
  duration: DURATION,
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
    errors: ['count==0'],
  },
};

const BASE_HEADERS = { 'Content-Type': 'application/json' };

export default function () {
  // Health check
  const healthRes = http.get(`${BASE_URL}/health`);
  check(healthRes, {
    'health status is 200': (r) => r.status === 200,
  }) || errorCount.add(1);

  // List states
  const statesRes = http.get(`${BASE_URL}/api/v1/states`, BASE_HEADERS);
  check(statesRes, {
    'list states status is 200': (r) => r.status === 200,
  }) || errorCount.add(1);

  // Create state
  const createRes = http.post(
    `${BASE_URL}/api/v1/states`,
    JSON.stringify({ name: 'k6-load', description: 'load test', color: 'blue' }),
    BASE_HEADERS
  );
  check(createRes, {
    'create state status is 201': (r) => r.status === 201,
  }) || errorCount.add(1);

  sleep(0.5);
}
