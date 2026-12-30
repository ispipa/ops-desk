import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Incident {
  id: number;
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'open' | 'in_progress' | 'resolved' | 'closed';
  created_at: string;
  updated_at: string;
  category: string;
}

@Injectable({
  providedIn: 'root',
})
export class IncidentsService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = '/api/v1/incidents/';

  list(): Observable<Incident[]> {
    return this.http.get<Incident[]>(this.baseUrl);
  }

  create(incident: Omit<Incident, 'id' | 'created_at' | 'updated_at'>): Observable<Incident> {
    return this.http.post<Incident>(this.baseUrl, incident);
  }
}
