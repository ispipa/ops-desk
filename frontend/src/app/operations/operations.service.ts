import { inject } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Service } from '@angular/core';
import { Operation, OperationCreate, OperationStats, HttpError } from '../models';

@Service()
export class OperationsService {
  private readonly http = inject(HttpClient);
  private readonly apiUrl = '/api/v1/operations';

  list(filters?: { status?: string | null; priority?: string | null }): Observable<Operation[]> {
    let params = new HttpParams();
    if (filters?.status) {
      params = params.set('status', filters.status);
    }
    if (filters?.priority) {
      params = params.set('priority', filters.priority);
    }
    return this.http.get<Operation[]>(`${this.apiUrl}/`, { params });
  }

  get(id: number): Observable<Operation> {
    return this.http.get<Operation>(`${this.apiUrl}/${id}`);
  }

  create(operation: OperationCreate): Observable<Operation> {
    return this.http.post<Operation>(`${this.apiUrl}/`, operation);
  }

  update(id: number, operation: Partial<OperationCreate>): Observable<Operation> {
    return this.http.put<Operation>(`${this.apiUrl}/${id}`, operation);
  }

  delete(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/${id}`);
  }

  stats(): Observable<OperationStats> {
    return this.http.get<OperationStats>(`${this.apiUrl}/stats`);
  }
}