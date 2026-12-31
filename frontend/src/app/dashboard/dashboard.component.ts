import { Component, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { form, required } from '@angular/forms/signals';
import { FormField } from '@angular/forms/signals';
import { OperationsService } from '../operations/operations.service';
import { Operation, OperationCreate } from '../models';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, FormField],
  templateUrl: './dashboard.component.html',
  styleUrl: './dashboard.component.css',
})
export class DashboardComponent {
  private readonly service = inject(OperationsService);

  readonly error = signal<string | null>(null);
  readonly loading = signal(false);

  readonly stats = signal({
    total: 0,
    by_status: {} as Record<string, number>,
    by_priority: {} as Record<string, number>,
  });

  readonly selectedStatus = signal<string | null>(null);
  readonly selectedPriority = signal<string | null>(null);

  readonly model = signal({
    title: '',
    description: '',
    priority: 'medium' as 'low' | 'medium' | 'high' | 'critical',
    status: 'open' as 'open' | 'in_progress' | 'resolved' | 'closed',
    category: '',
  });

  readonly form = form(this.model, (schemaPath) => {
    required(schemaPath.title);
  });

  constructor() {
    this.loadStats();
  }

  loadStats(): void {
    this.loading.set(true);
    this.service
      .list({
        status: this.selectedStatus(),
        priority: this.selectedPriority(),
      })
      .subscribe({
        next: (data) => {
          this.stats.set({
            total: data.length,
            by_status: this.aggregateByStatus(data),
            by_priority: this.aggregateByPriority(data),
          });
          this.loading.set(false);
        },
        error: () => {
          this.error.set('Failed to load operations');
          this.loading.set(false);
        },
      });
  }

  private aggregateByStatus(operations: Operation[]): Record<string, number> {
    const counts = operations.reduce(
      (acc, op) => {
        acc[op.status] = (acc[op.status] || 0) + 1;
        return acc;
      },
      {} as Record<string, number>
    );
    return counts;
  }

  private aggregateByPriority(operations: Operation[]): Record<string, number> {
    const counts = operations.reduce(
      (acc, op) => {
        acc[op.priority] = (acc[op.priority] || 0) + 1;
        return acc;
      },
      {} as Record<string, number>
    );
    return counts;
  }

  onSubmit(): void {
    if (!this.form().valid() || this.loading()) {
      return;
    }
    this.error.set(null);
    this.service.create(this.model()).subscribe({
      next: () => {
        this.loadStats();
        this.form().value.set({
          title: '',
          description: '',
          priority: 'medium',
          status: 'open',
          category: '',
        });
      },
      error: () => {
        this.error.set('Failed to create operation');
      },
    });
  }

  deleteOperation(id: number): void {
    if (!confirm('¿Seguro que quieres borrar esta operación?')) {
      return;
    }
    this.service.delete(id).subscribe({
      next: () => this.loadStats(),
      error: () => this.error.set('Failed to delete operation'),
    });
  }
}