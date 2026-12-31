import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from './auth.service';
import { Router } from '@angular/router';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css'],
})
export class RegisterComponent {
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  username = '';
  password = '';
  confirmPassword = '';
  error: string | null = null;

  onSubmit(): void {
    this.error = null;
    if (this.password !== this.confirmPassword) {
      this.error = 'Las contraseñas no coinciden';
      return;
    }
    this.auth.register({ username: this.username, password: this.password }).subscribe({
      next: () => this.router.navigateByUrl('/login'),
      error: (err: { error?: { detail?: string } }) => {
        this.error = err.error?.detail || 'No se pudo registrar';
      },
    });
  }

  login(): void {
    this.router.navigateByUrl('/login');
  }
}
