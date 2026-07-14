package com.cropshift.controller;

import com.cropshift.model.Farmer;
import com.cropshift.repository.FarmerRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@RequestMapping("/api/farmer")
public class FarmerController {

    @Autowired private FarmerRepository farmerRepo;

    private Farmer getCurrentFarmer() {
        String email = SecurityContextHolder.getContext().getAuthentication().getName();
        return farmerRepo.findByEmail(email).orElseThrow();
    }

    @GetMapping("/profile")
    public ResponseEntity<?> getProfile() {
        Farmer f = getCurrentFarmer();
        return ResponseEntity.ok(Map.of(
            "id", f.getId(), "name", f.getName(), "email", f.getEmail(),
            "phone", f.getPhone() != null ? f.getPhone() : "",
            "location", f.getLocation() != null ? f.getLocation() : "",
            "state", f.getState() != null ? f.getState() : "",
            "landArea", f.getLandArea() != null ? f.getLandArea() : 0,
            "soilType", f.getSoilType() != null ? f.getSoilType() : "",
            "primaryCrop", f.getPrimaryCrop() != null ? f.getPrimaryCrop() : ""
        ));
    }

    @PutMapping("/profile")
    public ResponseEntity<?> updateProfile(@RequestBody Map<String, Object> updates) {
        Farmer f = getCurrentFarmer();
        if (updates.containsKey("name")) f.setName((String) updates.get("name"));
        if (updates.containsKey("phone")) f.setPhone((String) updates.get("phone"));
        if (updates.containsKey("location")) f.setLocation((String) updates.get("location"));
        if (updates.containsKey("state")) f.setState((String) updates.get("state"));
        if (updates.containsKey("soilType")) f.setSoilType((String) updates.get("soilType"));
        if (updates.containsKey("primaryCrop")) f.setPrimaryCrop((String) updates.get("primaryCrop"));
        if (updates.containsKey("landArea")) f.setLandArea(Double.parseDouble(updates.get("landArea").toString()));
        farmerRepo.save(f);
        return ResponseEntity.ok(Map.of("message", "Profile updated successfully"));
    }

    @GetMapping("/dashboard")
    public ResponseEntity<?> getDashboard() {
        Farmer f = getCurrentFarmer();
        return ResponseEntity.ok(Map.of(
            "farmerName", f.getName(),
            "location", f.getLocation() != null ? f.getLocation() : "Tamil Nadu",
            "landArea", f.getLandArea() != null ? f.getLandArea() : 0,
            "primaryCrop", f.getPrimaryCrop() != null ? f.getPrimaryCrop() : "Groundnut"
        ));
    }
}
