INSERT INTO doctors (full_name, specialty, email) VALUES
('Dr. Sarah Mitchell', 'Cardiology', 'sarah.mitchell@clinic.com'),
('Dr. James Patel', 'General Practice', 'james.patel@clinic.com'),
('Dr. Priya Sharma', 'Pediatrics', 'priya.sharma@clinic.com'),
('Dr. Robert Chen', 'Orthopedics', 'robert.chen@clinic.com')
ON CONFLICT (email) DO NOTHING;

INSERT INTO patients (full_name, email, phone, date_of_birth) VALUES
('Alice Johnson', 'alice.j@email.com', '555-0101', '1985-03-15'),
('Bob Williams', 'bob.w@email.com', '555-0102', '1990-07-22'),
('Carol Davis', 'carol.d@email.com', '555-0103', '1978-11-08'),
('David Brown', 'david.b@email.com', '555-0104', '2000-01-30'),
('Emma Wilson', 'emma.w@email.com', '555-0105', '1965-05-12')
ON CONFLICT (email) DO NOTHING;

INSERT INTO appointments (patient_id, doctor_id, scheduled_time, status, notes) VALUES
(1, 1, NOW() - INTERVAL '3 days', 'completed', 'Follow-up ECG required'),
(2, 2, NOW() - INTERVAL '2 days', 'completed', 'Annual check'),
(3, 3, NOW() + INTERVAL '1 day', 'scheduled', 'Pediatric consultation'),
(4, 4, NOW() + INTERVAL '3 days', 'scheduled', 'Knee pain evaluation'),
(5, 1, NOW() - INTERVAL '1 day', 'cancelled', 'Patient requested cancel');

INSERT INTO notifications (appointment_id, status, sent_at) VALUES
(1, 'sent', NOW() - INTERVAL '3 days 1 hour'),
(2, 'sent', NOW() - INTERVAL '2 days 1 hour'),
(3, 'pending', NULL),
(4, 'pending', NULL),
(5, 'failed', NULL);
