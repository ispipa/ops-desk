import { TestBed } from '@angular/core/testing';
import { CommonModule } from '@angular/common';
import { of } from 'rxjs';
import { describe, it, expect, beforeEach } from 'vitest';
import { ReportsComponent } from './reports.component';
import { OperationsService } from '../operations/operations.service';

describe('ReportsComponent', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [CommonModule, ReportsComponent],
      providers: [
        {
          provide: OperationsService,
          useValue: {
            stats: () =>
              of({
                total: 5,
                by_status: { open: 2, closed: 1, in_progress: 1, resolved: 1 },
                by_priority: { low: 1, medium: 2, high: 1, critical: 1 },
              }),
          },
        },
      ],
    }).compileComponents();
  });

  it('should create the reports component', () => {
    const fixture = TestBed.createComponent(ReportsComponent);
    const component = fixture.componentInstance;
    expect(component).toBeTruthy();
  });

  it('should render stats summary', () => {
    const fixture = TestBed.createComponent(ReportsComponent);
    fixture.detectChanges();
    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.textContent).toContain('Reportes Operaciones');
  });
});