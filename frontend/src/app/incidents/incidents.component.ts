import { Component, OnInit, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { Incident, IncidentsService } from './incidents.service';

type IncidentCreate = Omit<Incident, 'id' | 'created_at' | 'updated_at'>;

@Component({
  selector: 'app-incidents',
  standalone: true,
  imports: [ReactiveFormsModule],
  templateUrl: './incidents.component.html',
  styleUrl: './incidents.component.css',
})
export class IncidentsComponent implements OnInit {
  private readonly service = inject(IncidentsService);

  readonly incidents = signal<Incident[]>([]);
  readonly error = signal<string | null>(null);
  readonly loading = signal(false);

  readonly form = new FormGroup({
    title: new FormControl('', { nonNullable: true, validators: [Validators.required, Validators.minLength(1)] }),
    description: new FormControl('', { nonNullable: true }),
    priority: new FormControl('medium', { nonNullable: true }),
    status: new FormControl('open', { nonNullable: true }),
    category: new FormControl('', { nonNullable: true }),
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
    if (this.form.invalid || this.loading()) {
      return;
    }
    const values = this.form.getRawValue() as IncidentCreate;
    if (values.title.trim() === '') {
      return;
    }
    this.service.create(values).subscribe({
      next: () => {
        this.form.reset();
        this.loadIncidents();
      },
      error: () => {
        this.error.set('Failed to create incident');
      },
    });
  }
}