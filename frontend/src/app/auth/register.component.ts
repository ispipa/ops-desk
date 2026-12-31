import { Component, inject, signal } from '@angular/core';
import { FormField } from '@angular/forms/signals';
import { form, required, validate, minLength } from '@angular/forms/signals';
import { HttpError } from '../models';
import { AuthService } from './auth.service';
import { Router } from '@angular/router';

interface RegisterData {
  username: string;
  password: string;
  confirmPassword: string;
}

@Component({
  selector: 'app-register',
  imports: [FormField],
  templateUrl: './register.component.html',
  styleUrl: './register.component.css',
})
export class RegisterComponent {
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  readonly error = signal<string | null>(null);
  readonly submitting = signal(false);

  readonly model = signal<RegisterData>({
    username: '',
    password: '',
    confirmPassword: '',
  });

  readonly form = form(this.model, (schemaPath) => {
    required(schemaPath.username);
    required(schemaPath.password);
    minLength(schemaPath.password, 6);
    required(schemaPath.confirmPassword);

    validate(
      schemaPath.confirmPassword,
      ({ valueOf }) => {
        if (valueOf(schemaPath.confirmPassword) !== valueOf(schemaPath.password)) {
          return { kind: 'password-mismatch', message: 'Las contraseñas no coinciden' };
        }
        return undefined;
      }
    );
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
    this.auth.register(this.model()).subscribe({
      next: () => this.router.navigateByUrl('/login'),
      error: (err: HttpError) => {
        this.error.set(err?.error?.detail || 'No se pudo registrar');
        this.submitting.set(false);
      },
    });
  }

  login(): void {
    this.router.navigateByUrl('/login');
  }
}