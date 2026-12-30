import { Component, OnInit, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Incident, IncidentsService } from './incidents.service';

type IncidentCreate = Omit<Incident, 'id' | 'created_at' | 'updated_at'>;

@Component({
  selector: 'app-incidents',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './incidents.component.html',
  styleUrl: './incidents.component.css',
})
export class IncidentsComponent implements OnInit {
  private readonly service = inject(IncidentsService);

  readonly incidents = signal<Incident[]>([]);
  readonly error = signal<string | null>(null);
  readonly loading = signal(false);

  newIncident: IncidentCreate = {
    title: '',
    description: '',
    priority: 'medium',
    status: 'open',
    category: '',
  };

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
    if (this.newIncident.title.trim() === '') {
      return;
    }
    this.service.create(this.newIncident).subscribe({
      next: () => {
        this.resetForm();
        this.loadIncidents();
      },
      error: () => {
        this.error.set('Failed to create incident');
      },
    });
  }

  private resetForm(): void {
    this.newIncident = {
      title: '',
      description: '',
      priority: 'medium',
      status: 'open',
      category: '',
    };
  }
}