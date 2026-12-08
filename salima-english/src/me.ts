// DEMO: "who am I" for the student side. The real app uses sign-in (parent account for children).
import { useEffect, useState } from 'react';
import { backend, type Student } from './backend';

const KEY = 'salima.me';
export function useMe(): [Student | null, Student[], (id: string) => void] {
  const [students, setStudents] = useState<Student[]>([]);
  const [id, setId] = useState<string>(() => localStorage.getItem(KEY) ?? '');
  useEffect(() => {
    backend.listStudents().then(setStudents);
  }, []);
  const set = (v: string) => {
    localStorage.setItem(KEY, v);
    setId(v);
  };
  return [students.find((s) => s.id === id) ?? null, students, set];
}
