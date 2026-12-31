import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable, map, tap } from 'rxjs';
import { Router } from '@angular/router';

const TOKEN_KEY = 'opsdesk_access_token';

export interface AuthCredentials {
  username: string;
  password: string;
}

export interface RegisterPayload {
  username: string;
  password: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  expires_in: number;
}

@Injectable({
  providedIn: 'root',
})
export class AuthService {
  private readonly http = inject(HttpClient);
  private readonly router = inject(Router);
  private readonly token$ = new BehaviorSubject<string | null>(
    typeof localStorage !== 'undefined' ? localStorage.getItem(TOKEN_KEY) : null
  );

  /** Emits true when a token is stored, false otherwise. */
  readonly isAuthenticated$: Observable<boolean> = this.token$.pipe(
    map((token) => token !== null)
  );

  /** Get current token (null if not logged in). */
  get token(): string | null {
    return this.token$.value;
  }

  /** Emit stored token value to observers. */
  readonly tokenChanged = this.token$.asObservable();

  private readonly baseUrl = '/api/v1/auth';

  register(payload: RegisterPayload): Observable<AuthResponse> {
    return this.http.post<AuthResponse>(`${this.baseUrl}/register`, payload);
  }

  login(credentials: AuthCredentials): Observable<AuthResponse> {
    return this.http.post<AuthResponse>(`${this.baseUrl}/login`, credentials).pipe(
      tap((res) => this.saveToken(res.access_token))
    );
  }

  refresh(): Observable<AuthResponse> {
    const token = this.token;
    if (!token) {
      throw new Error('No token to refresh');
    }
    return this.http
      .post<AuthResponse>(`${this.baseUrl}/refresh`, {}, { headers: { Authorization: `Bearer ${token}` } })
      .pipe(tap((res) => this.saveToken(res.access_token)));
  }

  me(): Observable<any> {
    const token = this.token;
    if (!token) {
      throw new Error('Not authenticated');
    }
    return this.http.get(`${this.baseUrl}/me`, { headers: { Authorization: `Bearer ${token}` } });
  }

  changePassword(oldPassword: string, newPassword: string): Observable<unknown> {
    const token = this.token;
    if (!token) {
      throw new Error('Not authenticated');
    }
    return this.http.post(
      `${this.baseUrl}/change-password`,
      { old_password: oldPassword, new_password: newPassword },
      { headers: { Authorization: `Bearer ${token}` } }
    );
  }

  logout(): void {
    localStorage.removeItem(TOKEN_KEY);
    this.token$.next(null);
    this.router.navigateByUrl('/login');
  }

  private saveToken(token: string): void {
    localStorage.setItem(TOKEN_KEY, token);
    this.token$.next(token);
  }
}
