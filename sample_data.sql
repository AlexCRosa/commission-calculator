-- sample_data.sql
-- Insert sample data for AutoDealer Pro dashboard testing
-- Copy this file to Docker container: docker cp sample_data.sql mysql-comm-app:/tmp/
-- Execute with: docker exec mysql-comm-app mysql -u root -p'S4eb!2025_SQLpower!' commissions_db -e "source /tmp/sample_data.sql"

-- Clear existing data: docker exec -it mysql-comm-app mysql -u root -pS4eb!2025_SQLpower! -e "DROP DATABASE IF EXISTS commissions_db; CREATE DATABASE commissions_db;"
-- Check no data is present: docker exec -it mysql-comm-app mysql -u root -pS4eb!2025_SQLpower! commissions_db -e "SHOW TABLES;"

-- Insert sample users
INSERT INTO commissions_employeeuser (
    username, first_name, last_name, email, password, employee_number,
    phone_number, tax_county, tax_state, tax_withholding, k401_contribution, is_manager,mfa_enabled,
    is_staff, is_active, is_superuser, date_joined
) VALUES
-- Manager
('manager1', 'Sarah', 'Johnson', 'sarah.johnson@autodealerpro.com',
 'P@ssword123', 'MGR002', '555-0201',
 'Wake County', 'NC', 24.00, 6.00, 1, 0, 1, 1, 0, '2025-01-15 10:00:00'),

-- Salesperson 1
('salesperson1', 'Robert', 'Williams', 'robert.williams@autodealerpro.com',
 'P@ssword123', 'EMP005', '555-0202',
 'Wake County', 'NC', 22.00, 5.00, 0, 0, 0, 1, 0, '2025-02-01 10:00:00'),

-- Salesperson 2
('salesperson2', 'Maria', 'Garcia', 'maria.garcia@autodealerpro.com',
 'P@ssword123', 'EMP006', '555-0203',
 'Durham County', 'NC', 23.00, 4.50, 0, 0, 0, 1, 0, '2025-02-15 10:00:00'),

-- Salesperson 3
('salesperson3', 'James', 'Martinez', 'james.martinez@autodealerpro.com',
 'P@ssword123', 'EMP007', '555-0204',
 'Mecklenburg County', 'NC', 22.50, 6.00, 0, 0, 0, 1, 0, '2025-03-01 10:00:00');

-- Insert sample cars for April-September 2025
INSERT INTO commissions_car (
    stock_number, vin, make, model, year, color, trim, `condition`, cost_price, sale_price, status
) VALUES
-- April 2025 cars
('401', '4HGBH41JXMN409001', 'Honda', 'Accord', 2024, 'Silver', 'Sport', 'New', 24000.00, 31500.00, 'Available'),
('402', '4HGBH41JXMN409002', 'Toyota', 'Camry', 2024, 'White', 'XLE', 'New', 26000.00, 33800.00, 'Available'),
('403', '4HGBH41JXMN409003', 'Ford', 'Explorer', 2023, 'Black', 'XLT', 'Used', 28000.00, 36500.00, 'Sold'),
('404', '4HGBH41JXMN409004', 'Chevrolet', 'Silverado', 2024, 'Red', 'LT', 'New', 35000.00, 45200.00, 'Sold'),
('405', '4HGBH41JXMN409005', 'Nissan', 'Altima', 2024, 'Gray', 'SV', 'New', 22000.00, 28900.00, 'Sold'),
('406', '4HGBH41JXMN409006', 'Hyundai', 'Tucson', 2023, 'Blue', 'SEL', 'Used', 24000.00, 31200.00, 'Sold'),
('407', '4HGBH41JXMN409007', 'Mazda', 'CX-5', 2024, 'White', 'Touring', 'New', 27000.00, 35100.00, 'Sold'),
('408', '4HGBH41JXMN409008', 'Volkswagen', 'Jetta', 2023, 'Black', 'SE', 'Used', 18000.00, 23400.00, 'Sold'),
('409', '4HGBH41JXMN409009', 'Kia', 'Sorento', 2024, 'Silver', 'LX', 'New', 30000.00, 39000.00, 'Available'),
('410', '4HGBH41JXMN409010', 'Subaru', 'Outback', 2024, 'Green', 'Base', 'New', 28000.00, 36400.00, 'Sold'),
('411', '4HGBH41JXMN409011', 'Jeep', 'Wrangler', 2023, 'Yellow', 'Sport', 'Used', 32000.00, 41600.00, 'Available'),
('412', '4HGBH41JXMN409012', 'Ram', '1500', 2024, 'White', 'Tradesman', 'New', 38000.00, 49400.00, 'Sold'),
('413', '4HGBH41JXMN409013', 'BMW', '3 Series', 2023, 'Blue', '330i', 'Used', 35000.00, 45500.00, 'Sold'),
('414', '4HGBH41JXMN409014', 'Mercedes-Benz', 'C-Class', 2024, 'Black', 'C300', 'New', 42000.00, 54600.00, 'Sold'),
('415', '4HGBH41JXMN409015', 'Audi', 'Q5', 2023, 'Gray', 'Premium', 'Used', 40000.00, 52000.00, 'Sold'),

-- May 2025 cars
('501', '5HGBH41JXMN509001', 'Honda', 'CR-V', 2024, 'Red', 'EX', 'New', 28000.00, 36400.00, 'Available'),
('502', '5HGBH41JXMN509002', 'Toyota', 'Highlander', 2024, 'Silver', 'LE', 'New', 36000.00, 46800.00, 'Sold'),
('503', '5HGBH41JXMN509003', 'Ford', 'F-150', 2023, 'Blue', 'XLT', 'Used', 35000.00, 45500.00, 'Available'),
('504', '5HGBH41JXMN509004', 'Chevrolet', 'Equinox', 2024, 'White', 'LT', 'New', 26000.00, 33800.00, 'Sold'),
('505', '5HGBH41JXMN509005', 'Nissan', 'Rogue', 2024, 'Black', 'SV', 'New', 27000.00, 35100.00, 'Sold'),
('506', '5HGBH41JXMN509006', 'Hyundai', 'Santa Fe', 2023, 'Gray', 'SEL', 'Used', 28000.00, 36400.00, 'Available'),
('507', '5HGBH41JXMN509007', 'Mazda', 'CX-9', 2024, 'White', 'Sport', 'New', 35000.00, 45500.00, 'Available'),
('508', '5HGBH41JXMN509008', 'Volkswagen', 'Atlas', 2023, 'Silver', 'SE', 'Used', 30000.00, 39000.00, 'Sold'),
('509', '5HGBH41JXMN509009', 'Kia', 'Telluride', 2024, 'Blue', 'LX', 'New', 38000.00, 49400.00, 'Sold'),
('510', '5HGBH41JXMN509010', 'Subaru', 'Ascent', 2024, 'Green', 'Base', 'New', 33000.00, 42900.00, 'Sold'),
('511', '5HGBH41JXMN509011', 'Jeep', 'Grand Cherokee', 2023, 'Black', 'Laredo', 'Used', 38000.00, 49400.00, 'Sold'),
('512', '5HGBH41JXMN509012', 'Ram', '2500', 2024, 'Red', 'Big Horn', 'New', 48000.00, 62400.00, 'Sold'),
('513', '5HGBH41JXMN509013', 'BMW', 'X3', 2023, 'White', 'xDrive30i', 'Used', 42000.00, 54600.00, 'Sold'),
('514', '5HGBH41JXMN509014', 'Mercedes-Benz', 'GLC', 2024, 'Gray', '300', 'New', 45000.00, 58500.00, 'Sold'),
('515', '5HGBH41JXMN509015', 'Audi', 'Q7', 2023, 'Black', 'Premium', 'Used', 52000.00, 67600.00, 'Sold'),

-- June 2025 cars
('601', '6HGBH41JXMN609001', 'Honda', 'Pilot', 2024, 'Silver', 'EX-L', 'New', 38000.00, 49400.00, 'Available'),
('602', '6HGBH41JXMN609002', 'Toyota', 'RAV4', 2024, 'Blue', 'XLE', 'New', 30000.00, 39000.00, 'Sold'),
('603', '6HGBH41JXMN609003', 'Ford', 'Edge', 2023, 'White', 'SEL', 'Used', 28000.00, 36400.00, 'Sold'),
('604', '6HGBH41JXMN609004', 'Chevrolet', 'Traverse', 2024, 'Black', 'LS', 'New', 32000.00, 41600.00, 'Sold'),
('605', '6HGBH41JXMN609005', 'Nissan', 'Pathfinder', 2024, 'Gray', 'S', 'New', 34000.00, 44200.00, 'Available'),
('606', '6HGBH41JXMN609006', 'Hyundai', 'Palisade', 2023, 'Red', 'SEL', 'Used', 38000.00, 49400.00, 'Available'),
('607', '6HGBH41JXMN609007', 'Mazda', 'Mazda3', 2024, 'Silver', 'Select', 'New', 23000.00, 29900.00, 'Sold'),
('608', '6HGBH41JXMN609008', 'Volkswagen', 'Tiguan', 2023, 'Blue', 'S', 'Used', 26000.00, 33800.00, 'Sold'),
('609', '6HGBH41JXMN609009', 'Kia', 'Sportage', 2024, 'White', 'LX', 'New', 26000.00, 33800.00, 'Sold'),
('610', '6HGBH41JXMN609010', 'Subaru', 'Forester', 2024, 'Green', 'Base', 'New', 26000.00, 33800.00, 'Sold'),
('611', '6HGBH41JXMN609011', 'Jeep', 'Compass', 2023, 'Black', 'Sport', 'Used', 24000.00, 31200.00, 'Sold'),
('612', '6HGBH41JXMN609012', 'GMC', 'Sierra', 2024, 'Red', 'SLE', 'New', 42000.00, 54600.00, 'Sold'),
('613', '6HGBH41JXMN609013', 'BMW', 'X5', 2023, 'Gray', 'xDrive40i', 'Used', 55000.00, 71500.00, 'Sold'),
('614', '6HGBH41JXMN609014', 'Mercedes-Benz', 'GLE', 2024, 'White', '350', 'New', 58000.00, 75400.00, 'Sold'),
('615', '6HGBH41JXMN609015', 'Lexus', 'RX', 2023, 'Black', '350', 'Used', 48000.00, 62400.00, 'Sold'),

-- July 2025 cars
('701', '7HGBH41JXMN709001', 'Honda', 'Civic', 2024, 'Blue', 'Sport', 'New', 24000.00, 31200.00, 'Available'),
('702', '7HGBH41JXMN709002', 'Toyota', 'Corolla', 2024, 'Silver', 'LE', 'New', 22000.00, 28600.00, 'Available'),
('703', '7HGBH41JXMN709003', 'Ford', 'Mustang', 2023, 'Red', 'GT', 'Used', 40000.00, 52000.00, 'Sold'),
('704', '7HGBH41JXMN709004', 'Chevrolet', 'Malibu', 2024, 'White', 'LT', 'New', 24000.00, 31200.00, 'Available'),
('705', '7HGBH41JXMN709005', 'Nissan', 'Sentra', 2024, 'Black', 'SV', 'New', 21000.00, 27300.00, 'Available'),
('706', '7HGBH41JXMN709006', 'Hyundai', 'Elantra', 2023, 'Gray', 'SEL', 'Used', 19000.00, 24700.00, 'Sold'),
('707', '7HGBH41JXMN709007', 'Mazda', 'Mazda6', 2024, 'Blue', 'Touring', 'New', 28000.00, 36400.00, 'Available'),
('708', '7HGBH41JXMN709008', 'Volkswagen', 'Passat', 2023, 'Silver', 'SE', 'Used', 22000.00, 28600.00, 'Sold'),
('709', '7HGBH41JXMN709009', 'Kia', 'K5', 2024, 'White', 'LX', 'New', 25000.00, 32500.00, 'Available'),
('710', '7HGBH41JXMN709010', 'Subaru', 'Legacy', 2024, 'Green', 'Base', 'New', 24000.00, 31200.00, 'Available'),
('711', '7HGBH41JXMN709011', 'Dodge', 'Charger', 2023, 'Black', 'SXT', 'Used', 32000.00, 41600.00, 'Sold'),
('712', '7HGBH41JXMN709012', 'GMC', 'Canyon', 2024, 'Red', 'Elevation', 'New', 35000.00, 45500.00, 'Pending'),
('713', '7HGBH41JXMN709013', 'Acura', 'TLX', 2023, 'Gray', 'Base', 'Used', 36000.00, 46800.00, 'Sold'),
('714', '7HGBH41JXMN709014', 'Infiniti', 'Q50', 2024, 'White', 'Pure', 'New', 40000.00, 52000.00, 'Available'),
('715', '7HGBH41JXMN709015', 'Lexus', 'ES', 2023, 'Black', '350', 'Used', 42000.00, 54600.00, 'Sold'),

-- August 2025 cars
('801', '8HGBH41JXMN809001', 'Honda', 'Odyssey', 2024, 'Silver', 'EX', 'New', 35000.00, 45500.00, 'Available'),
('802', '8HGBH41JXMN809002', 'Toyota', 'Sienna', 2024, 'Blue', 'LE', 'New', 36000.00, 46800.00, 'Available'),
('803', '8HGBH41JXMN809003', 'Ford', 'Expedition', 2023, 'White', 'XLT', 'Used', 52000.00, 67600.00, 'Sold'),
('804', '8HGBH41JXMN809004', 'Chevrolet', 'Tahoe', 2024, 'Black', 'LS', 'New', 55000.00, 71500.00, 'Available'),
('805', '8HGBH41JXMN809005', 'Nissan', 'Armada', 2024, 'Gray', 'SV', 'New', 50000.00, 65000.00, 'Available'),
('806', '8HGBH41JXMN809006', 'Hyundai', 'Ioniq', 2023, 'Red', 'SEL', 'Used', 32000.00, 41600.00, 'Sold'),
('807', '8HGBH41JXMN809007', 'Mazda', 'MX-5', 2024, 'Yellow', 'Sport', 'New', 28000.00, 36400.00, 'Available'),
('808', '8HGBH41JXMN809008', 'Volkswagen', 'Arteon', 2023, 'Silver', 'SE', 'Used', 35000.00, 45500.00, 'Sold'),
('809', '8HGBH41JXMN809009', 'Kia', 'Carnival', 2024, 'White', 'LX', 'New', 33000.00, 42900.00, 'Available'),
('810', '8HGBH41JXMN809010', 'Subaru', 'WRX', 2024, 'Blue', 'Base', 'New', 30000.00, 39000.00, 'Available'),
('811', '8HGBH41JXMN809011', 'Dodge', 'Durango', 2023, 'Black', 'SXT', 'Used', 40000.00, 52000.00, 'Sold'),
('812', '8HGBH41JXMN809012', 'GMC', 'Yukon', 2024, 'Gray', 'SLE', 'New', 60000.00, 78000.00, 'Pending'),
('813', '8HGBH41JXMN809013', 'Acura', 'MDX', 2023, 'White', 'Base', 'Used', 48000.00, 62400.00, 'Sold'),
('814', '8HGBH41JXMN809014', 'Infiniti', 'QX60', 2024, 'Silver', 'Pure', 'New', 47000.00, 61100.00, 'Available'),
('815', '8HGBH41JXMN809015', 'Lexus', 'GX', 2023, 'Black', '460', 'Used', 58000.00, 75400.00, 'Sold'),

-- September 2025 cars
('901', '9HGBH41JXMN909001', 'Honda', 'Ridgeline', 2024, 'Red', 'Sport', 'New', 38000.00, 49400.00, 'Available'),
('902', '9HGBH41JXMN909002', 'Toyota', 'Tacoma', 2024, 'Gray', 'SR5', 'New', 32000.00, 41600.00, 'Sold'),
('903', '9HGBH41JXMN909003', 'Ford', 'Ranger', 2023, 'Blue', 'XLT', 'Used', 30000.00, 39000.00, 'Pending'),
('904', '9HGBH41JXMN909004', 'Chevrolet', 'Colorado', 2024, 'White', 'WT', 'New', 28000.00, 36400.00, 'Available'),
('905', '9HGBH41JXMN909005', 'Nissan', 'Frontier', 2024, 'Black', 'SV', 'New', 30000.00, 39000.00, 'Available'),
('906', '9HGBH41JXMN909006', 'Hyundai', 'Kona', 2023, 'Silver', 'SEL', 'Used', 22000.00, 28600.00, 'Sold'),
('907', '9HGBH41JXMN909007', 'Mazda', 'CX-30', 2024, 'Red', 'Select', 'New', 25000.00, 32500.00, 'Available'),
('908', '9HGBH41JXMN909008', 'Volkswagen', 'ID.4', 2023, 'White', 'Pro', 'Used', 38000.00, 49400.00, 'Pending'),
('909', '9HGBH41JXMN909009', 'Kia', 'Seltos', 2024, 'Gray', 'LX', 'New', 23000.00, 29900.00, 'Available'),
('910', '9HGBH41JXMN909010', 'Subaru', 'Crosstrek', 2024, 'Green', 'Base', 'New', 24000.00, 31200.00, 'Available'),
('911', '9HGBH41JXMN909011', 'Jeep', 'Gladiator', 2023, 'Yellow', 'Sport', 'Used', 42000.00, 54600.00, 'Sold'),
('912', '9HGBH41JXMN909012', 'Ram', '3500', 2024, 'Black', 'Tradesman', 'New', 52000.00, 67600.00, 'Available'),
('913', '9HGBH41JXMN909013', 'Cadillac', 'XT5', 2023, 'Silver', 'Luxury', 'Used', 45000.00, 58500.00, 'Sold'),
('914', '9HGBH41JXMN909014', 'Lincoln', 'Nautilus', 2024, 'White', 'Base', 'New', 43000.00, 55900.00, 'Available'),
('915', '9HGBH41JXMN909015', 'Lexus', 'NX', 2023, 'Blue', '300', 'Used', 40000.00, 52000.00, 'Sold'),

-- October 2025 cars
('1001', '1HGBH41JXMN010001', 'Honda', 'Fit', 2024, 'Orange', 'Sport', 'New', 16000.00, 20800.00, 'Available'),
('1002', '1HGBH41JXMN010002', 'Toyota', 'Yaris', 2024, 'Yellow', 'LE', 'New', 15000.00, 19500.00, 'Available'),
('1003', '1HGBH41JXMN010003', 'Ford', 'EcoSport', 2023, 'Green', 'SE', 'Used', 20000.00, 26000.00, 'Available'),
('1004', '1HGBH41JXMN010004', 'Chevrolet', 'Spark', 2024, 'Blue', 'LS', 'New', 14000.00, 18200.00, 'Available'),
('1005', '1HGBH41JXMN010005', 'Nissan', 'Versa', 2024, 'Red', 'S', 'New', 15000.00, 19500.00, 'Available'),
('1006', '1HGBH41JXMN010006', 'Hyundai', 'Accent', 2023, 'Silver', 'SEL', 'Used', 16000.00, 20800.00, 'Available'),
('1007', '1HGBH41JXMN010007', 'Mazda', 'CX-3', 2024, 'White', 'Sport', 'New', 22000.00, 28600.00, 'Available'),
('1008', '1HGBH41JXMN010008', 'Volkswagen', 'Golf', 2023, 'Black', 'S', 'Used', 21000.00, 27300.00, 'Available'),
('1009', '1HGBH41JXMN010009', 'Kia', 'Rio', 2024, 'Gray', 'LX', 'New', 16000.00, 20800.00, 'Available'),
('1010', '1HGBH41JXMN010010', 'Subaru', 'Impreza', 2024, 'Blue', 'Base', 'New', 20000.00, 26000.00, 'Available'),
('1011', '1HGBH41JXMN010011', 'Dodge', 'Journey', 2023, 'Red', 'SXT', 'Used', 25000.00, 32500.00, 'Available'),
('1012', '1HGBH41JXMN010012', 'GMC', 'Acadia', 2024, 'White', 'SLE', 'New', 40000.00, 52000.00, 'Available'),
('1013', '1HGBH41JXMN010013', 'Buick', 'Encore', 2023, 'Silver', 'Preferred', 'Used', 24000.00, 31200.00, 'Available'),
('1014', '1HGBH41JXMN010014', 'Chrysler', 'Pacifica', 2024, 'Black', 'Touring', 'New', 38000.00, 49400.00, 'Available'),
('1015', '1HGBH41JXMN010015', 'Jeep', 'Renegade', 2023, 'Green', 'Sport', 'Used', 22000.00, 28600.00, 'Available'),

-- November 2025 cars
('1101', '1HGBH41JXMN110001', 'Honda', 'HR-V', 2024, 'Blue', 'EX', 'New', 24000.00, 31200.00, 'Available'),
('1102', '1HGBH41JXMN110002', 'Toyota', 'Venza', 2024, 'White', 'LE', 'New', 32000.00, 41600.00, 'Available'),
('1103', '1HGBH41JXMN110003', 'Ford', 'Bronco', 2023, 'Red', 'Base', 'Used', 40000.00, 52000.00, 'Available'),
('1104', '1HGBH41JXMN110004', 'Chevrolet', 'Blazer', 2024, 'Black', 'LT', 'New', 35000.00, 45500.00, 'Available'),
('1105', '1HGBH41JXMN110005', 'Nissan', 'Murano', 2024, 'Gray', 'SL', 'New', 34000.00, 44200.00, 'Available'),
('1106', '1HGBH41JXMN110006', 'Hyundai', 'Venue', 2023, 'Silver', 'SEL', 'Used', 20000.00, 26000.00, 'Available'),
('1107', '1HGBH41JXMN110007', 'Mazda', 'CX-50', 2024, 'Red', 'Preferred', 'New', 30000.00, 39000.00, 'Available'),
('1108', '1HGBH41JXMN110008', 'Volkswagen', 'Golf GTI', 2023, 'Blue', 'SE', 'Used', 28000.00, 36400.00, 'Available'),
('1109', '1HGBH41JXMN110009', 'Kia', 'Stinger', 2024, 'White', 'GT-Line', 'New', 40000.00, 52000.00, 'Available'),
('1110', '1HGBH41JXMN110010', 'Subaru', 'Baja', 2024, 'Green', 'Base', 'New', 27000.00, 35100.00, 'Available'),
('1111', '1HGBH41JXMN110011', 'Dodge', 'Challenger', 2023, 'Black', 'SXT', 'Used', 35000.00, 45500.00, 'Available'),
('1112', '1HGBH41JXMN110012', 'GMC', 'Terrain', 2024, 'Gray', 'SLE', 'New', 32000.00, 41600.00, 'Available'),
('1113', '1HGBH41JXMN110013', 'Buick', 'Envision', 2023, 'Silver', 'Essence', 'Used', 36000.00, 46800.00, 'Available'),
('1114', '1HGBH41JXMN110014', 'Chrysler', '300', 2024, 'White', 'Touring', 'New', 33000.00, 42900.00, 'Available'),
('1115', '1HGBH41JXMN110015', 'Jeep', 'Liberty', 2023, 'Red', 'Sport', 'Used', 28000.00, 36400.00, 'Available');

-- Insert sample sale reports for April-September 2025
INSERT INTO commissions_salereport (
    date_sold, car_id, employee_id, sale_price, withholding, payout, status
) VALUES
('2025-04-25', (SELECT id FROM commissions_car WHERE stock_number = '411'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 41600.00, 660.00, 1740.00, 'approved'),
('2025-04-26', (SELECT id FROM commissions_car WHERE stock_number = '412'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 49400.00, 812.25, 2037.75, 'approved'),
('2025-04-28', (SELECT id FROM commissions_car WHERE stock_number = '413'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 45500.00, 708.75, 1916.25, 'approved'),
('2025-04-29', (SELECT id FROM commissions_car WHERE stock_number = '414'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 54600.00, 866.25, 2283.75, 'approved'),
('2025-04-30', (SELECT id FROM commissions_car WHERE stock_number = '415'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 52000.00, 855.00, 2145.00, 'approved'),

-- May 2025 sales (15 sales)
('2025-05-22', (SELECT id FROM commissions_car WHERE stock_number = '511'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 49400.00, 783.75, 2066.25, 'approved'),
('2025-05-24', (SELECT id FROM commissions_car WHERE stock_number = '512'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 62400.00, 1026.00, 2574.00, 'approved'),
('2025-05-26', (SELECT id FROM commissions_car WHERE stock_number = '513'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 54600.00, 850.50, 2299.50, 'approved'),
('2025-05-28', (SELECT id FROM commissions_car WHERE stock_number = '514'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 58500.00, 928.13, 2446.88, 'approved'),
('2025-05-30', (SELECT id FROM commissions_car WHERE stock_number = '515'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 67600.00, 1111.50, 2788.50, 'approved'),

-- June 2025 sales (15 sales)
('2025-06-21', (SELECT id FROM commissions_car WHERE stock_number = '611'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 31200.00, 495.00, 1305.00, 'approved'),
('2025-06-23', (SELECT id FROM commissions_car WHERE stock_number = '612'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 54600.00, 897.75, 2252.25, 'approved'),
('2025-06-25', (SELECT id FROM commissions_car WHERE stock_number = '613'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 71500.00, 1113.75, 3011.25, 'pending'),
('2025-06-27', (SELECT id FROM commissions_car WHERE stock_number = '614'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 75400.00, 1196.25, 3153.75, 'approved'),
('2025-06-29', (SELECT id FROM commissions_car WHERE stock_number = '615'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 62400.00, 1026.00, 2574.00, 'approved'),

-- July 2025 sales (15 sales)
('2025-07-21', (SELECT id FROM commissions_car WHERE stock_number = '711'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 41600.00, 660.00, 1740.00, 'approved'),
('2025-07-23', (SELECT id FROM commissions_car WHERE stock_number = '712'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 45500.00, 748.13, 1876.88, 'pending'),
('2025-07-25', (SELECT id FROM commissions_car WHERE stock_number = '713'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 46800.00, 729.00, 1971.00, 'approved'),
('2025-07-27', (SELECT id FROM commissions_car WHERE stock_number = '714'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 52000.00, 825.00, 2175.00, 'approved'),
('2025-07-29', (SELECT id FROM commissions_car WHERE stock_number = '715'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 54600.00, 897.75, 2252.25, 'pending'),

-- August 2025 sales (15 sales)
('2025-08-21', (SELECT id FROM commissions_car WHERE stock_number = '811'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 52000.00, 825.00, 2175.00, 'approved'),
('2025-08-23', (SELECT id FROM commissions_car WHERE stock_number = '812'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 78000.00, 1282.50, 3217.50, 'approved'),
('2025-08-25', (SELECT id FROM commissions_car WHERE stock_number = '813'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 62400.00, 972.00, 2628.00, 'pending'),
('2025-08-27', (SELECT id FROM commissions_car WHERE stock_number = '814'), (SELECT id FROM commissions_employeeuser WHERE username = 'manager1'), 61100.00, 1057.50, 2467.50, 'approved'),
('2025-08-29', (SELECT id FROM commissions_car WHERE stock_number = '815'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 75400.00, 1239.75, 3110.25, 'approved'),

-- September 2025 sales (15 sales)
('2025-09-21', (SELECT id FROM commissions_car WHERE stock_number = '911'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 54600.00, 866.25, 2283.75, 'approved'),
('2025-09-22', (SELECT id FROM commissions_car WHERE stock_number = '912'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 67600.00, 1111.50, 2788.50, 'approved'),
('2025-09-23', (SELECT id FROM commissions_car WHERE stock_number = '913'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 58500.00, 911.25, 2463.75, 'denied'),
('2025-09-24', (SELECT id FROM commissions_car WHERE stock_number = '914'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 55900.00, 886.88, 2338.13, 'approved'),
('2025-09-25', (SELECT id FROM commissions_car WHERE stock_number = '915'), (SELECT id FROM commissions_employeeuser WHERE username = 'manager1'), 52000.00, 900.00, 2100.00, 'approved'),

-- October2025 sales (15 sales)
('2025-10-21', (SELECT id FROM commissions_car WHERE stock_number = '1011'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 32500.00, 515.63, 1359.38, 'approved'),
('2025-10-23', (SELECT id FROM commissions_car WHERE stock_number = '1012'), (SELECT id FROM commissions_employeeuser WHERE username = 'manager1'), 52000.00, 900.00, 2100.00, 'approved'),
('2025-10-25', (SELECT id FROM commissions_car WHERE stock_number = '1013'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 31200.00, 486.00, 1314.00, 'pending'),
('2025-10-27', (SELECT id FROM commissions_car WHERE stock_number = '1014'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 49400.00, 783.75, 2066.25, 'approved'),
('2025-10-29', (SELECT id FROM commissions_car WHERE stock_number = '1015'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 28600.00, 470.25, 1179.75, 'pending'),

-- November 2025 sales (15 sales)
('2025-11-01', (SELECT id FROM commissions_car WHERE stock_number = '1111'), (SELECT id FROM commissions_employeeuser WHERE username = 'manager1'), 45500.00, 787.50, 1837.50, 'approved'),
('2025-11-03', (SELECT id FROM commissions_car WHERE stock_number = '1112'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 41600.00, 684.00, 1716.00, 'approved'),
('2025-11-05', (SELECT id FROM commissions_car WHERE stock_number = '1113'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson1'), 46800.00, 729.00, 1971.00, 'approved'),
('2025-11-07', (SELECT id FROM commissions_car WHERE stock_number = '1114'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson2'), 42900.00, 680.63, 1794.38, 'approved'),
('2025-11-09', (SELECT id FROM commissions_car WHERE stock_number = '1115'), (SELECT id FROM commissions_employeeuser WHERE username = 'salesperson3'), 36400.00, 598.50, 1501.50, 'approved');
-- Summary of inserted data:
-- 4 employees (1 manager, 3 salespeople)
-- 90 cars (15 per month for April-September 2025)
-- 90 sales (15 per month for April-September 2025, with ~5-6 pending approval)
--
-- Note: Passwords are dummy hashes. Set actual passwords using Django shell:
-- python manage.py shell

-- from commissions.models import EmployeeUser
-- for username in ['manager1', 'salesperson1', 'salesperson2', 'salesperson3']:
--     user = EmployeeUser.objects.get(username=username)
--     user.set_password('password123')
--     user.save()