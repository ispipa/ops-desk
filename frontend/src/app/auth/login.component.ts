import { Component, inject, signal } from '@angular/core';
import { FormField } from '@angular/forms/signals';
import { form, required } from '@angular/forms/signals';
import { HttpError } from '../models';
import { AuthService } from './auth.service';
import { Router } from '@angular/router';

interface LoginData {
  username: string;
  password: string;
}

@Component({
  selector: 'app-login',
  imports: [FormField],
  templateUrl: './login.component.html',
  styleUrl: './login.component.css',
})
export class LoginComponent {
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  readonly error = signal<string | null>(null);
  readonly submitting = signal(false);

  readonly model = signal<LoginData>({ username: '', password: '' });

  readonly form = form(this.model, (schemaPath) => {
    required(schemaPath.username);
    required(schemaPath.password);
  });

  onSubmit(): void {
    if (this.submitting()) {
      return;
    }
    if (!this.form().valid()) {
      return;
    }
    this.error.set(null);
    this.submitting.set(true);
    this.auth.login(this.model()).subscribe({
      next: () => this.router.navigateByUrl('/incidents'),
      error: (err: HttpError) => {
        this.error.set(err?.error?.detail || 'Credenciales inválidas');
        this.submitting.set(false);
      },
    });
  }

  register(): void {
    this.router.navigateByUrl('/register');
  }
}