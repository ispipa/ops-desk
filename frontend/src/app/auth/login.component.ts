import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from './auth.service';
import { Router } from '@angular/router';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css'],
})
export class LoginComponent {
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  username = '';
  password = '';
  error: string | null = null;

  onSubmit(): void {
    this.error = null;
    this.auth.login({ username: this.username, password: this.password }).subscribe({
      next: () => this.router.navigateByUrl('/incidents'),
      error: (err: any) => {
        this.error = err?.error?.detail || 'Credenciales inválidas';
      },
    });
  }

  register(): void {
    this.router.navigateByUrl('/register');
  }
}
