import { Service, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { State, Priority, Assignee, StateCreate, PriorityCreate, AssigneeCreate } from '../models';

@Service()
export class OperationsService {
  private readonly http = inject(HttpClient);

  // States
  getStates(): Observable<State[]> {
    return this.http.get<State[]>('/api/v1/states/');
  }
  createState(payload: StateCreate): Observable<State> {
    return this.http.post<State>('/api/v1/states/', payload);
  }
  deleteState(id: number): Observable<unknown> {
    return this.http.delete<unknown>(`/api/v1/states/${id}`);
  }

  // Priorities
  getPriorities(): Observable<Priority[]> {
    return this.http.get<Priority[]>('/api/v1/priorities/');
  }
  createPriority(payload: PriorityCreate): Observable<Priority> {
    return this.http.post<Priority>('/api/v1/priorities/', payload);
  }
  deletePriority(id: number): Observable<unknown> {
    return this.http.delete<unknown>(`/api/v1/priorities/${id}`);
  }

  // Assignees
  getAssignees(): Observable<Assignee[]> {
    return this.http.get<Assignee[]>('/api/v1/assignees/');
  }
  createAssignee(payload: AssigneeCreate): Observable<Assignee> {
    return this.http.post<Assignee>('/api/v1/assignees/', payload);
  }
  deleteAssignee(id: number): Observable<unknown> {
    return this.http.delete<unknown>(`/api/v1/assignees/${id}`);
  }
}
