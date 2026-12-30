import { Routes } from '@angular/router';
import { IncidentsComponent } from './incidents/incidents.component';

export const routes: Routes = [
  { path: '', redirectTo: 'incidents', pathMatch: 'full' },
  { path: 'incidents', component: IncidentsComponent, title: 'Incidents' },
  { path: '**', redirectTo: 'incidents' },
];