export interface State {
  id: number;
  name: string;
  description: string;
  color: string;
}

export interface Priority {
  id: number;
  name: string;
  description: string;
  color: string;
}

export interface Assignee {
  id: number;
  name: string;
  email: string;
  role: string;
}

export interface StateCreate {
  name: string;
  description: string;
  color: string;
}

export interface PriorityCreate {
  name: string;
  description: string;
  color: string;
}

export interface AssigneeCreate {
  name: string;
  email: string;
  role: string;
}

export interface Operation {
  id: number;
  title: string;
  description: string | null;
  status: string;
  priority: string;
  category: string | null;
  state_id: number | null;
  priority_id: number | null;
  assignee_id: number | null;
  created_at: string;
  updated_at: string | null;
}

export interface OperationCreate {
  title: string;
  description?: string | null;
  priority: string;
  category?: string | null;
  state_id?: number | null;
  priority_id?: number | null;
  assignee_id?: number | null;
}

export interface OperationStats {
  total: number;
  by_status: Record<string, number>;
  by_priority: Record<string, number>;
}

export interface OperationUpdate {
  title?: string;
  description?: string | null;
  status?: string;
  priority?: string;
  category?: string | null;
  state_id?: number | null;
  priority_id?: number | null;
  assignee_id?: number | null;
}