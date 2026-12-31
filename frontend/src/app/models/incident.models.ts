export interface Incident {
  id: number;
  title: string;
  description: string;
  priority: 'low' | 'medium' | 'high' | 'critical';
  status: 'open' | 'in_progress' | 'resolved' | 'closed';
  created_at: string;
  updated_at: string;
  category: string;
}

export type IncidentCreate = Omit<Incident, 'id' | 'created_at' | 'updated_at'>;