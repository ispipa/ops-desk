import { Component, OnInit, inject, signal } from '@angular/core';
import { FormField } from '@angular/forms/signals';
import { form, required } from '@angular/forms/signals';
import { Incident, IncidentCreate } from '../models';
import { IncidentsService } from './incidents.service';

interface IncidentFormData {
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'open' | 'in_progress' | 'resolved' | 'closed';
  category: string;
}

@Component({
  selector: 'app-incidents',
  imports: [FormField],
  templateUrl: './incidents.component.html',
  styleUrl: './incidents.component.css',
})
export class IncidentsComponent implements OnInit {
  private readonly service = inject(IncidentsService);

  readonly incidents = signal<Incident[]>([]);
  readonly error = signal<string | null>(null);
  readonly loading = signal(false);

  readonly model = signal<IncidentFormData>({
    title: '',
    description: '',
    priority: 'medium',
    status: 'open',
    category: '',
  });

  readonly form = form(this.model, (schemaPath) => {
    required(schemaPath.title);
  });

  ngOnInit(): void {
    this.loadIncidents();
  }

  loadIncidents(): void {
    this.loading.set(true);
    this.error.set(null);
    this.service.list().subscribe({
      next: (data) => {
        this.incidents.set(data);
        this.loading.set(false);
      },
      error: () => {
        this.error.set('Failed to load incidents');
        this.loading.set(false);
      },
    });
  }

  createIncident(): void {
    if (!this.form().valid() || this.loading()) {
      return;
    }
    const values = this.model() as IncidentCreate;
    if (values.title.trim() === '') {
      return;
    }
    this.service.create(values).subscribe({
      next: () => {
        this.form().value.set({
          title: '',
          description: '',
          priority: 'medium',
          status: 'open',
          category: '',
        });
        this.loadIncidents();
      },
      error: () => {
        this.error.set('Failed to create incident');
      },
    });
  }
}