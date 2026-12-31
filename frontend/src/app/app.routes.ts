import { Routes } from '@angular/router';
import { IncidentsComponent } from './incidents/incidents.component';
import { DashboardComponent } from './dashboard/dashboard.component';
import { ReportsComponent } from './reports/reports.component';
import { LoginComponent } from './auth/login.component';
import { RegisterComponent } from './auth/register.component';
import { authGuard } from './auth/auth.guard';

export const routes: Routes = [
  { path: '', redirectTo: 'incidents', pathMatch: 'full' },
  { path: 'login', component: LoginComponent, title: 'Login' },
  { path: 'register', component: RegisterComponent, title: 'Registro' },
  {
    path: 'incidents',
    component: IncidentsComponent,
    title: 'Incidents',
    canActivate: [authGuard],
  },
  {
    path: 'dashboard',
    component: DashboardComponent,
    title: 'Dashboard',
    canActivate: [authGuard],
  },
  {
    path: 'reports',
    component: ReportsComponent,
    title: 'Reports',
    canActivate: [authGuard],
  },
  { path: '**', redirectTo: 'incidents' },
];
