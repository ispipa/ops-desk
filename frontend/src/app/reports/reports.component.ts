import { Component, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { OperationStats } from '../models';
import { OperationsService } from '../operations/operations.service';

@Component({
  selector: 'app-reports',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './reports.component.html',
  styleUrl: './reports.component.css',
})
export class ReportsComponent {
  private readonly service = inject(OperationsService);

  readonly error = signal<string | null>(null);
  readonly loading = signal(false);
  readonly stats = signal<OperationStats>({
    total: 0,
    by_status: {},
    by_priority: {},
  });

  constructor() {
    this.loadStats();
  }

  loadStats(): void {
    this.loading.set(true);
    this.service.stats().subscribe({
      next: (data) => {
        this.stats.set(data);
        this.loading.set(false);
      },
      error: () => {
        this.error.set('Failed to load reports');
        this.loading.set(false);
      },
    });
  }
}